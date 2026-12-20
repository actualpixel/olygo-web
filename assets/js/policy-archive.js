/* Display only the immutable versions recorded by the archive tool. */
(async function () {
  var status = document.getElementById('policy-archive-status');
  var list = document.getElementById('policy-archive-list');
  if (!status || !list) return;
  try {
    var response = await fetch('/policies/versions.json', { cache: 'no-cache' });
    if (!response.ok) throw new Error('Archive unavailable');
    var entries = Object.entries(await response.json()).filter(function (entry) {
      return /^policies\/(terms|privacy|community-guidelines|child-safety|safety|grievance|delete-account)\/[A-Za-z0-9][A-Za-z0-9._-]{0,79}\.html$/.test(entry[0]);
    });
    entries.sort(function (left, right) {
      return right[1].effectiveDate.localeCompare(left[1].effectiveDate) || left[0].localeCompare(right[0]);
    });
    for (var entry of entries) {
      var row = document.createElement('li');
      var link = document.createElement('a');
      link.href = '/' + entry[0];
      link.textContent = entry[1].document.replaceAll('-', ' ') + ' — ' + entry[1].version;
      row.append(link, ' (effective ' + entry[1].effectiveDate + ')');
      list.append(row);
    }
    status.textContent = entries.length ? '' : 'No approved policy versions have been archived yet.';
  } catch (error) {
    status.textContent = 'Policy version history is currently unavailable.';
  }
})();
