// Copies your YouTube stats into this Google Sheet once a day.
// It can only read YouTube. It cannot post, edit or delete anything there.
// Run updateStats once by hand. After that it runs itself every morning.

function updateStats() {
  var notes = [];
  var channels = YouTube.Channels.list('snippet,statistics,contentDetails', { mine: true }).items || [];
  if (!channels.length) throw new Error('No YouTube channel on the account you picked. Pick the NFL channel.');
  var ch = channels[0];
  var ids = 'channel==' + ch.id;
  var start = ch.snippet.publishedAt.slice(0, 10);
  var end = Utilities.formatDate(new Date(), 'America/Los_Angeles', 'yyyy-MM-dd');

  // Asks for one report. A report YouTube refuses is noted, and the rest carry on.
  function report(name, opts) {
    try {
      opts.ids = ids; opts.startDate = start; opts.endDate = end;
      return YouTubeAnalytics.Reports.query(opts).rows || [];
    } catch (e) {
      notes.push(name + ': ' + e.message);
      return [];
    }
  }

  // The newest 50 uploads, with live view counts.
  var uploads = ch.contentDetails.relatedPlaylists.uploads;
  var videoIds = (YouTube.PlaylistItems.list('contentDetails', { playlistId: uploads, maxResults: 50 }).items || [])
    .map(function (i) { return i.contentDetails.videoId; });
  var videos = videoIds.length
    ? YouTube.Videos.list('snippet,statistics,contentDetails,status', { id: videoIds.join(','), maxResults: 50 }).items || []
    : [];
  var filter = 'video==' + videoIds.join(',');

  var watch = {}, thumbs = {};
  if (videoIds.length) {
    report('Watch time', {
      dimensions: 'video', filters: filter, maxResults: 50, sort: '-views',
      metrics: 'views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,shares,subscribersGained'
    }).forEach(function (r) { watch[r[0]] = r.slice(1); });
    report('Impressions', {
      dimensions: 'video', filters: filter, maxResults: 50, sort: '-videoThumbnailImpressions',
      metrics: 'videoThumbnailImpressions,videoThumbnailImpressionsClickRate'
    }).forEach(function (r) { thumbs[r[0]] = r.slice(1); });
  }
  var blank = ['', '', '', '', '', '', ''];
  write('Videos', ['Video ID', 'Title', 'Published', 'Length', 'Privacy', 'Live views', 'Live likes', 'Live comments',
    'Views (delayed)', 'Engaged views', 'Minutes watched', 'Avg seconds watched', 'Avg % watched', 'Shares', 'Subs gained',
    'Impressions', 'Click rate'],
    videos.map(function (v) {
      var s = v.statistics || {};
      return [v.id, v.snippet.title, v.snippet.publishedAt, v.contentDetails.duration, v.status.privacyStatus,
        s.viewCount || 0, s.likeCount || 0, s.commentCount || 0].concat(watch[v.id] || blank, thumbs[v.id] || ['', '']);
    }));

  // Where viewers came from and when they left, for the 15 newest videos with views.
  var sources = [], retention = [];
  videos.filter(function (v) { return Number((v.statistics || {}).viewCount) > 0; }).slice(0, 15).forEach(function (v) {
    report('Traffic, ' + v.snippet.title, {
      dimensions: 'insightTrafficSourceType', filters: 'video==' + v.id, metrics: 'views,estimatedMinutesWatched', sort: '-views'
    }).forEach(function (r) { sources.push([v.id, v.snippet.title].concat(r)); });
    report('Retention, ' + v.snippet.title, {
      dimensions: 'elapsedVideoTimeRatio', filters: 'video==' + v.id, metrics: 'audienceWatchRatio,relativeRetentionPerformance'
    }).forEach(function (r) { retention.push([v.id, v.snippet.title].concat(r)); });
  });
  write('Traffic', ['Video ID', 'Title', 'Source', 'Views', 'Minutes watched'], sources);
  write('Retention', ['Video ID', 'Title', 'Point in video (0-1)', 'Share still watching', 'Compared with similar videos'], retention);
  write('Daily', ['Day', 'Views', 'Minutes watched', 'Subs gained', 'Subs lost'],
    report('Daily', { dimensions: 'day', metrics: 'views,estimatedMinutesWatched,subscribersGained,subscribersLost', sort: 'day' }));

  write('Status', ['Item', 'Value'], [
    ['Channel', ch.snippet.title], ['Subscribers', ch.statistics.subscriberCount],
    ['Total views', ch.statistics.viewCount], ['Last updated', new Date().toISOString()]
  ].concat(notes.map(function (n) { return ['Not available', n]; })));

  var scheduled = ScriptApp.getProjectTriggers().some(function (t) { return t.getHandlerFunction() === 'updateStats'; });
  if (!scheduled) ScriptApp.newTrigger('updateStats').timeBased().everyDays(1).atHour(8).create();
  console.log('Done. Channel: ' + ch.snippet.title + '. Videos: ' + videos.length + '. Reports missing: ' + notes.length);
}

function write(name, head, rows) {
  var book = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = book.getSheetByName(name) || book.insertSheet(name);
  var all = [head].concat(rows).map(function (r) {
    // A title that starts with = would otherwise be treated as a formula.
    return r.map(function (c) { return typeof c === 'string' && /^[=+\-@]/.test(c) ? "'" + c : c; });
  });
  sheet.clearContents();
  sheet.getRange(1, 1, all.length, head.length).setValues(all);
}
