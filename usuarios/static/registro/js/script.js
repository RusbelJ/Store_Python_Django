document.querySelectorAll('.ver').forEach(boton => {
      boton.addEventListener('click', () => {
        const input = boton.parentElement.querySelector('input');
        input.type = input.type === 'password' ? 'text' : 'password';
      });
    });