// Greenledger — small progressive-enhancement helpers (no framework, no build step).

document.addEventListener('DOMContentLoaded', function () {
  initFormsetAdders();
});

/**
 * Generic Django formset "add another row" handler.
 * Expects a container with [data-formset] wrapping rows [data-formset-row]
 * and a button [data-formset-add]. Uses the management form's TOTAL_FORMS
 * input to clone the last row with updated indices.
 */
function initFormsetAdders() {
  document.querySelectorAll('[data-formset-add]').forEach(function (button) {
    var formsetName = button.getAttribute('data-formset-add');
    var container = document.querySelector('[data-formset="' + formsetName + '"]');
    var totalForms = document.getElementById('id_' + formsetName + '-TOTAL_FORMS');
    if (!container || !totalForms) return;

    button.addEventListener('click', function () {
      var rows = container.querySelectorAll('[data-formset-row]');
      var lastRow = rows[rows.length - 1];
      var newIndex = rows.length;
      var newRow = lastRow.cloneNode(true);

      // Reset field values and rewrite name/id indices.
      newRow.querySelectorAll('input, select, textarea').forEach(function (field) {
        var name = field.getAttribute('name');
        var id = field.getAttribute('id');
        if (name) field.setAttribute('name', name.replace(/-(\d+)-/, '-' + newIndex + '-'));
        if (id) field.setAttribute('id', id.replace(/-(\d+)-/, '-' + newIndex + '-'));
        if (field.type === 'checkbox') {
          field.checked = false;
        } else {
          field.value = '';
        }
      });

      container.appendChild(newRow);
      totalForms.value = newIndex + 1;
    });
  });

  // "Remove row" just checks the DELETE checkbox and hides the row for existing
  // formset rows, or removes brand-new (unsaved) rows outright.
  document.addEventListener('click', function (event) {
    var trigger = event.target.closest('[data-formset-remove]');
    if (!trigger) return;
    event.preventDefault();
    var row = trigger.closest('[data-formset-row]');
    var deleteCheckbox = row.querySelector('input[type="checkbox"][name$="-DELETE"]');
    if (deleteCheckbox) {
      deleteCheckbox.checked = true;
      row.style.display = 'none';
    } else {
      row.remove();
    }
  });
}
