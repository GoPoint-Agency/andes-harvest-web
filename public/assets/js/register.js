/*
 * Registro de clientes (/register y /registro).
 *
 * El sitio es estatico, asi que el formulario manda los datos al sistema
 * interno de Andes Harvest. Nada de lo que se envia aparece en ningun lado
 * hasta que alguien de la empresa lo revisa y lo aprueba.
 */
(function () {
  var form = document.querySelector('form.register-form');
  if (!form) return;

  var API = form.getAttribute('data-api');
  var LANG = form.getAttribute('data-lang') === 'es' ? 'es' : 'en';

  var T = {
    en: {
      captcha: 'Loading…',
      sending: 'Sending…',
      send: 'Send',
      empresa: 'Please enter your company name.',
      vacio: 'Please fill in at least one detail besides the company name.',
      sinCaptcha: 'Please answer the question below.',
      captchaMal: 'That answer is not right. Please try again.',
      muchos: 'Too many attempts. Please try again in a few minutes.',
      falla: 'We could not send your details. Please try again, or write to sales@andesharvest.com.',
    },
    es: {
      captcha: 'Cargando…',
      sending: 'Enviando…',
      send: 'Enviar',
      empresa: 'Escribe el nombre de tu empresa.',
      vacio: 'Completa al menos un dato además del nombre de la empresa.',
      sinCaptcha: 'Responde la pregunta de abajo.',
      captchaMal: 'Esa respuesta no es correcta. Inténtalo de nuevo.',
      muchos: 'Demasiados intentos. Vuelve a probar en unos minutos.',
      falla: 'No pudimos enviar tus datos. Inténtalo otra vez o escríbenos a sales@andesharvest.com.',
    },
  }[LANG];

  var preguntaEl = form.querySelector('.captcha-pregunta');
  var tokenEl = form.querySelector('input[name="captcha_token"]');
  var avisoEl = form.querySelector('.aviso');
  var boton = form.querySelector('button[type="submit"]');

  function aviso(texto, esError) {
    avisoEl.textContent = texto || '';
    avisoEl.className = 'aviso' + (esError ? ' error' : '');
  }

  /* Un desafio nuevo por carga y otro despues de cada intento fallido: el que
     ya se uso o vencio no sirve. */
  function pedirCaptcha() {
    preguntaEl.textContent = T.captcha;
    return fetch(API + '?lang=' + LANG, { cache: 'no-store' })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        preguntaEl.textContent = d.pregunta;
        tokenEl.value = d.token;
      })
      .catch(function () {
        preguntaEl.textContent = '—';
      });
  }

  pedirCaptcha();

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    aviso('');

    var datos = {};
    var fd = new FormData(form);
    fd.forEach(function (v, k) { datos[k] = typeof v === 'string' ? v.trim() : v; });

    if (!datos.empresa) {
      aviso(T.empresa, true);
      return;
    }
    if (!datos.captcha_respuesta) {
      aviso(T.sinCaptcha, true);
      return;
    }

    boton.disabled = true;
    boton.textContent = T.sending;

    fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(datos),
    })
      .then(function (r) {
        if (r.ok) {
          form.classList.add('hide');
          document.querySelector('.register-done').classList.add('show');
          return null;
        }
        return r.json().catch(function () { return {}; }).then(function (d) {
          if (d.error === 'captcha') aviso(T.captchaMal, true);
          else if (d.error === 'too_many') aviso(T.muchos, true);
          else if (d.error === 'empresa_requerida') aviso(T.empresa, true);
          else if (d.error === 'empty') aviso(T.vacio, true);
          else aviso(T.falla, true);
          return pedirCaptcha();
        });
      })
      .catch(function () {
        aviso(T.falla, true);
        return pedirCaptcha();
      })
      .then(function () {
        boton.disabled = false;
        boton.textContent = T.send;
        var resp = form.querySelector('input[name="captcha_respuesta"]');
        if (resp) resp.value = '';
      });
  });
})();
