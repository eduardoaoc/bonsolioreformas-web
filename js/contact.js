(() => {
  const form = document.querySelector('.quote-form');
  if (!form) return;

  const notice = document.getElementById('quote-notice');
  form.querySelector('[aria-controls="quote-notice"]').addEventListener('click', () => notice.showModal());
  notice.querySelector('button').addEventListener('click', () => notice.close());

  const errors = {
    nombre: 'Indica tu nombre.',
    municipio: 'Indica el municipio de la obra.',
    reforma: 'Selecciona el tipo de reforma.',
    telefono: 'Introduce un teléfono válido con prefijo si es necesario.',
    correo: 'Introduce una dirección de correo válida.'
  };
  function validate(field) {
    const value = field.value.trim();
    const digits = value.replace(/\D/g, '');
    const invalidPhone = field.name === 'telefono' &&
      (!/^\+?[\d\s().-]+$/.test(value) || digits.length < 7 || digits.length > 15);
    const invalid = (field.required && !value) || field.validity.typeMismatch || invalidPhone;
    field.setCustomValidity(invalid ? errors[field.name] : '');
  }

  // Localise validation before showing native browser feedback.
  form.noValidate = true;
  form.addEventListener('input', event => event.target.setCustomValidity(''));
  form.addEventListener('input', () => window.BonsolioAnalytics?.emit('form_start'), { once: true });
  form.addEventListener('submit', event => {
    event.preventDefault();
    for (const field of form.querySelectorAll('[name]')) validate(field);
    const privacy = form.querySelector('#quote-privacy');
    privacy.setCustomValidity(privacy.checked ? '' : 'Confirma que has leído el aviso de privacidad.');
    if (!form.reportValidity()) {
      window.BonsolioAnalytics?.emit('form_error');
      return;
    }

    const data = new FormData(form);
    const value = name => data.get(name).trim();
    const lines = [
      '¡Hola, Bonsolio Reformas! Soy ' + value('nombre') + '. Me gustaría solicitar un presupuesto.',
      '',
      'Tipo de reforma: ' + value('reforma'),
      'Municipio: ' + value('municipio'),
      'Teléfono: ' + value('telefono')
    ];
    if (value('correo')) lines.push('Correo electrónico: ' + value('correo'));
    if (value('proyecto')) lines.push('', 'Detalles del proyecto:', value('proyecto'));
    lines.push('', '¿Podríais indicarme los siguientes pasos? ¡Gracias!');

    const url = new URL(form.action);
    url.searchParams.set('text', lines.join('\n'));
    window.BonsolioAnalytics?.emit('whatsapp_click');
    window.location.assign(url.href);
  });

  document.querySelector('[data-contact-fallback]').hidden = true;
  form.hidden = false;
})();
