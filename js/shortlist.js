// Shortlist ticks on the stays page, saved in this browser (localStorage) only.
(function () {
  var box = document.getElementById('my-shortlist');
  var list = box && box.querySelector('ul');
  var inputs = document.querySelectorAll('.stay-card .shortlist input');

  function render() {
    if (!list) return;
    list.innerHTML = '';
    inputs.forEach(function (i) {
      if (!i.checked) return;
      var card = i.closest('.stay-card');
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = '#' + card.id;
      a.textContent = card.querySelector('h3').textContent;
      li.appendChild(a);
      list.appendChild(li);
    });
    box.hidden = !list.children.length;
  }

  inputs.forEach(function (i) {
    var key = 'japan2027:' + i.id;
    try { i.checked = localStorage.getItem(key) === '1'; } catch (e) {}
    i.closest('.stay-card').classList.toggle('picked', i.checked);
    i.addEventListener('change', function () {
      i.closest('.stay-card').classList.toggle('picked', i.checked);
      try { localStorage.setItem(key, i.checked ? '1' : '0'); } catch (e) {}
      render();
    });
  });
  render();
})();
