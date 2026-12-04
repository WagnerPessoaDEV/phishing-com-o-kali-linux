"use strict";

const feedback = document.querySelector("#feedback");
document.querySelector("#check").addEventListener("click", () => {
  const selected = document.querySelector('input[name="action"]:checked');
  feedback.hidden = false;
  if (!selected) {
    feedback.dataset.result = "empty";
    feedback.textContent = "Escolha uma alternativa para conferir o raciocínio.";
    return;
  }
  const correct = selected.value === "official";
  feedback.dataset.result = correct ? "correct" : "retry";
  feedback.textContent = correct
    ? "Boa decisão. Acesse o canal oficial de forma independente e reporte a mensagem. Não use o endereço indicado no aviso e não compartilhe senha ou código de verificação."
    : selected.value === "padlock"
      ? "HTTPS protege a conexão, mas não comprova a identidade do serviço. Um site fraudulento também pode usar HTTPS. Confira a situação pelo canal oficial."
      : "Responder à mensagem pode manter você em contato com quem enviou o golpe. Procure o suporte por um canal oficial que você já conhece.";
});

document.querySelector("#reset").addEventListener("click", () => {
  document.querySelectorAll('input[name="action"]').forEach((input) => { input.checked = false; });
  document.querySelectorAll("details").forEach((detail) => { detail.open = false; });
  feedback.hidden = true;
  feedback.textContent = "";
  delete feedback.dataset.result;
  document.querySelector('input[name="action"]').focus();
});
