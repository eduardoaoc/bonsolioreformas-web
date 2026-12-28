/* Business-logic tests, not a substitute for the real Playwright interaction test. */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const script = fs.readFileSync(path.join(__dirname, '../js/contact.js'), 'utf8');

function harness() {
  const events = [], navigations = [], handlers = new Map();
  function field(name, value = '', required = false) {
    return { name, value, required, validity: { typeMismatch: false }, error: '',
      setCustomValidity(error) { this.error = error; } };
  }
  const fields = [
    field('nombre', '', true), field('telefono', '', true),
    field('municipio', '', true), field('reforma', '', true),
    field('correo'), field('proyecto'),
  ];
  const byName = Object.fromEntries(fields.map(item => [item.name, item]));
  const privacy = { checked: false, error: '', setCustomValidity(error) { this.error = error; } };
  const button = { addEventListener() {} };
  const notice = { querySelector: () => button, showModal() {}, close() {} };
  const fallback = { hidden: false };
  const form = {
    hidden: true, action: 'https://wa.me/34642933588',
    querySelector(selector) { return selector === '#quote-privacy' ? privacy : button; },
    querySelectorAll: () => fields,
    addEventListener(event, listener, options) {
      handlers.set(event, [...(handlers.get(event) || []), { listener, once: options?.once }]);
    },
    reportValidity: () => !fields.some(item => item.error) && !privacy.error,
  };
  const document = {
    querySelector(selector) { return selector === '.quote-form' ? form : fallback; },
    getElementById: () => notice,
  };
  class FormData {
    get(name) { return byName[name].value; }
  }
  vm.runInNewContext(script, {
    document, FormData, URL,
    window: { BonsolioAnalytics: { emit: name => events.push(name) },
      location: { assign: address => navigations.push(address) } },
  });
  function fire(event, target) {
    const listeners = handlers.get(event) || [];
    handlers.set(event, listeners.filter(item => !item.once));
    listeners.forEach(item => item.listener({ target, preventDefault() {} }));
  }
  function fill(overrides = {}) {
    const values = { nombre: 'María Pérez', telefono: '+34 600 000 000', municipio: 'Bétera',
      reforma: 'Baño', ...overrides };
    for (const [name, value] of Object.entries(values)) {
      byName[name].value = value;
      fire('input', byName[name]);
    }
  }
  return { fields: byName, privacy, form, fallback, events, navigations, fill, fire };
}

test('invalid submissions never navigate or transmit contact values to analytics', () => {
  const s = harness();
  assert.equal(s.form.hidden, false);
  assert.equal(s.fallback.hidden, true);
  s.fire('submit');
  assert.match(s.fields.nombre.error, /nombre/);
  s.fill({ telefono: '123' });
  s.privacy.checked = true;
  s.fire('submit');
  assert.match(s.fields.telefono.error, /teléfono/);
  assert.equal(s.navigations.length, 0);
  assert.deepEqual(s.events, ['form_error', 'form_start', 'form_error']);
});

test('privacy acknowledgement is required before preparing the message', () => {
  const s = harness();
  s.fill();
  s.fire('submit');
  assert.match(s.privacy.error, /privacidad/);
  assert.equal(s.navigations.length, 0);
});

test('valid submission encodes the user fields, omits blanks and emits only event names', () => {
  const s = harness();
  s.fill();
  s.privacy.checked = true;
  s.fire('submit');
  assert.equal(s.navigations.length, 1);
  const target = new URL(s.navigations[0]);
  assert.equal(target.origin, 'https://wa.me');
  assert.equal(target.pathname, '/34642933588');
  const message = target.searchParams.get('text');
  for (const value of ['María Pérez', '+34 600 000 000', 'Bétera', 'Baño']) assert.ok(message.includes(value));
  assert.ok(!message.includes('Correo electrónico'));
  assert.ok(!message.includes('Detalles del proyecto'));
  assert.deepEqual(s.events, ['form_start', 'whatsapp_click']);
});

test('optional contact and multiline details are encoded without analytics PII', () => {
  const s = harness();
  s.fill({ correo: 'prueba+obra@example.com', proyecto: 'Azulejos & bañera.\n¿Ducha de 90 cm?' });
  s.privacy.checked = true;
  s.fire('submit');
  const message = new URL(s.navigations[0]).searchParams.get('text');
  assert.ok(message.includes('Correo electrónico: prueba+obra@example.com'));
  assert.ok(message.includes('Azulejos & bañera.\n¿Ducha de 90 cm?'));
  assert.deepEqual(s.events, ['form_start', 'whatsapp_click']);
});
