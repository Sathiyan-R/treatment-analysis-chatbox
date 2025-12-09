const ageInput = document.getElementById('age');
const genderInput = document.getElementById('gender');
const symptomsInput = document.getElementById('symptoms');
const sendBtn = document.getElementById('send');
const clearBtn = document.getElementById('clear');
const chat = document.getElementById('chat');

function appendMessage(text, who='bot') {
  const d = document.createElement('div');
  d.className = 'message ' + (who === 'user' ? 'user' : 'bot');
  d.innerHTML = `<div class="bubble">${text}</div>`;
  chat.appendChild(d);
  chat.scrollTop = chat.scrollHeight;
}

sendBtn.addEventListener('click', async () => {
  const age = ageInput.value.trim();
  const gender = genderInput.value;
  const symptoms = symptomsInput.value.trim();

  if (!age || !gender || !symptoms) {
    appendMessage('Please provide age, gender, and symptoms.', 'bot');
    return;
  }

  appendMessage(`Age: ${age}, Gender: ${gender}<br/>Symptoms: ${symptoms}`, 'user');

  sendBtn.disabled = true;
  sendBtn.textContent = 'Analyzing...';

  try {
    const res = await fetch('/api/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ age, gender, symptoms })
    });
    const data = await res.json();
    if (data.ok) {
      appendMessage(data.reply, 'bot');
    } else {
      appendMessage(data.error || 'Error analyzing.', 'bot');
    }
  } catch (err) {
    appendMessage('Server error: ' + err.message, 'bot');
  } finally {
    sendBtn.disabled = false;
    sendBtn.textContent = 'Analyze';
  }
});

clearBtn.addEventListener('click', () => {
  ageInput.value = '';
  genderInput.value = '';
  symptomsInput.value = '';
  chat.innerHTML = '';
});
