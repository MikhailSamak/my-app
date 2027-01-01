'use strict';
const one = selector => document.querySelector(selector);
const all = selector => Array.from(document.querySelectorAll(selector));

const bar = one('.bar');
const burger = one('.burger');
const language = one('.lang');
const select = one('#subject');
const message = one('#message');
const result = one('#result');
const manual = one('#manual');
const form = one('form');

if (burger) {
  function collapse() {
    bar.classList.remove('open');
    burger.setAttribute('aria-expanded', 'false');
  }
  burger.addEventListener('click', () => {
    language.open = false;
    burger.setAttribute('aria-expanded', String(bar.classList.toggle('open')));
    if (bar.classList.contains('open')) one('nav a').focus({preventScroll:true});
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.lang')) language.open = false;
    if (!event.target.closest('.burger')) collapse();
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (language.open) {
      language.open = false;
      one('.lang summary').focus();
    } else if (bar.classList.contains('open')) {
      collapse();
      burger.focus();
    }
  });
  all('.picker a').forEach(link => link.addEventListener('click', () => {
    link.hash = location.hash;
  }));

  const tabs = all('.pages button');
  const scenes = all('.scene');
  const topics = all('.topic');
  let active = 0;
  function switchTo(index) {
    active = (index + topics.length) % topics.length;
    tabs.forEach((tab, i) => {
      tab.setAttribute('aria-pressed', String(i === active));
      topics[i].hidden = i !== active;
      scenes[i].classList.toggle('visible', i === active);
    });
  }
  tabs.forEach((tab, i) => tab.addEventListener('click', () => switchTo(i)));
  all('[data-step]').forEach(button => button.addEventListener('click', () => {
    switchTo(active + Number(button.dataset.step));
  }));
  one('.controls').addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      switchTo(active + (event.key === 'ArrowLeft' ? -1 : 1));
      tabs[active].focus();
    }
  });
  let start;
  one('.introduction').addEventListener('touchstart', event => {
    start = event.touches.length === 1 ? event.touches[0] : null;
  }, {passive:true});
  one('.introduction').addEventListener('touchend', event => {
    if (!start) return;
    const dx = event.changedTouches[0].clientX - start.clientX;
    const dy = event.changedTouches[0].clientY - start.clientY;
    if (Math.abs(dx) > 65 && Math.abs(dx) > 2 * Math.abs(dy)) switchTo(active + (dx > 0 ? -1 : 1));
    start = null;
  }, {passive:true});
}

function resetResult() {
  result.textContent = '';
  manual.value = '';
  manual.hidden = true;
  message.setCustomValidity('');
}
form.addEventListener('input', resetResult);
one('#project')?.addEventListener('click', () => {
  select.selectedIndex = active + 1;
  resetResult();
});
all('[data-topic]').forEach(link => link.addEventListener('click', () => {
  select.selectedIndex = Number(link.dataset.topic) + 1;
  resetResult();
}));
const jobs = all('[data-work]');
const selectedJobs = () => jobs.filter(job => job.checked && !job.disabled)
  .map(job => job.dataset.work);

if (jobs.length) {
  const oil = one('#work-oil');
  const summary = one('.tf-selected');
  const list = one('.tf-selected ul');
  function updateScope() {
    const dry = select.selectedOptions[0].hasAttribute('data-dry');
    if (dry) oil.checked = false;
    oil.disabled = dry;
    one('#oil-reason').hidden = !dry;
    const names = selectedJobs();
    summary.hidden = !names.length;
    list.replaceChildren(...names.map(name => {
      const row = document.createElement('li');
      row.textContent = name;
      return row;
    }));
    resetResult();
  }
  form.addEventListener('change', event => {
    if (event.target === select || jobs.includes(event.target)) updateScope();
  });
  window.addEventListener('pageshow', updateScope);
  updateScope();
}

function draft() {
  if (!message.value.trim() && (!jobs.length || (!selectedJobs().length &&
      !all('[data-detail]').some(field => field.value.trim())))) {
    message.setCustomValidity(form.dataset.required);
    message.reportValidity();
    return null;
  }
  const subject = 'Progress-Elektro: ' + (form.dataset.service ? form.dataset.service + ' / ' : '') + select.selectedOptions[0].textContent;
  const body = all('[data-detail]').filter(field => field.value.trim())
    .map(field => field.dataset.detail + ': ' + field.value.trim());
  if (jobs.length) {
    const names = selectedJobs();
    body.unshift(form.dataset.selection + ': ' + (names.length ? names.join('; ') : form.dataset.empty));
  }
  if (message.value.trim()) body.push(message.value.trim());
  return {subject, body:body.join('\n')};
}
async function copyDraft() {
  const enquiry = draft();
  if (!enquiry) return;
  const text = enquiry.subject + '\n\n' + enquiry.body;
  try {
    await navigator.clipboard.writeText(text);
    result.textContent = form.dataset.success;
  } catch {
    manual.hidden = false;
    manual.value = text;
    manual.focus();
    manual.select();
    result.textContent = form.dataset.fallback;
  }
}
function mailLink(recipient, enquiry) {
  const subject = encodeURIComponent(enquiry.subject);
  const body = encodeURIComponent(enquiry.body);
  return 'mailto:' + recipient + '?subject=' + subject + '&body=' + body;
}
form.addEventListener('submit', event => {
  event.preventDefault();
  if (!form.dataset.email) return copyDraft();
  const enquiry = draft();
  if (!enquiry) return;
  window.location.href = mailLink(form.dataset.email, enquiry);
});
one('#copy').addEventListener('click', event => {
  if (event.currentTarget.type === 'button') copyDraft();
});
