// Saves checklist ticks in this browser (localStorage), so each person's progress stays on their own device.
document.querySelectorAll('.checklist input[type="checkbox"]').forEach(function (box) {
  var key = 'japan2027:' + box.id;
  var li = box.closest('li');
  try { box.checked = localStorage.getItem(key) === '1'; } catch (e) {}
  li.classList.toggle('done', box.checked);
  box.addEventListener('change', function () {
    li.classList.toggle('done', box.checked);
    try { localStorage.setItem(key, box.checked ? '1' : '0'); } catch (e) {}
  });
});
