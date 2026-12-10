document.addEventListener('DOMContentLoaded', function () {
  var input = document.getElementById('filter');
  if (!input) return;
  var items = Array.prototype.slice.call(document.querySelectorAll('[data-search]'));
  var heads = Array.prototype.slice.call(document.querySelectorAll('[data-bucket]'));
  input.addEventListener('input', function () {
    var q = input.value.toLowerCase();
    items.forEach(function (el) {
      el.style.display = (!q || el.getAttribute('data-search').toLowerCase().indexOf(q) !== -1) ? '' : 'none';
    });
    heads.forEach(function (el) {
      var bucket = el.getAttribute('data-bucket');
      var any = items.some(function (el2) { return el2.getAttribute('data-bucket') === bucket && el2.style.display !== 'none'; });
      el.style.display = any ? '' : 'none';
    });
  });
});
