// Saves ticks in this browser only (localStorage).
document.querySelectorAll('.checklist input[type="checkbox"]').forEach(function (box) {
  var key = 'nycweekends:' + box.id;
  var li = box.closest('li');
  try { box.checked = localStorage.getItem(key) === '1'; } catch (e) {}
  li.classList.toggle('done', box.checked);
  box.addEventListener('change', function () {
    li.classList.toggle('done', box.checked);
    try { localStorage.setItem(key, box.checked ? '1' : '0'); } catch (e) {}
  });
});
