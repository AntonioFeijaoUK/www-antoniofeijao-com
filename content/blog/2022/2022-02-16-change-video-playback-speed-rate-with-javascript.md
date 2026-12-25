---
title: "Change video playback speed with JavaScript"
description: "JavaScript snippet references for changing HTML video playback speed directly from browser console."
date: 2022-02-16
lastmod: 2026-12-25
topics: [general]
tags: ["javascript", "multimedia", "playbackrate", "video"]
aliases:
  - "/blog/2022/02/16/change-video-playback-speed-rate-with-javascript/"
  - "/javascript/multimedia/change-video-playback-speed-rate-with-javascript/"
---

Change video playback speed with JavaScript.

On the page with the video, open your browser's developer tools and run one of these commands in the console:

```js
document.getElementsByTagName("video")[0].playbackRate = 1.00
document.getElementsByTagName("video")[0].playbackRate = 1.50
document.getElementsByTagName("video")[0].playbackRate = 1.75
document.getElementsByTagName("video")[0].playbackRate = 2.00
document.getElementsByTagName("video")[0].playbackRate = 2.50
```

You can also save them as a bookmark (a "bookmarklet"). Create one bookmark per line and paste the line as the URL.

Sample with `querySelector('video')`:

```js
javascript: (function () {    document.querySelector('video').playbackRate = 1.00;})();
javascript: (function () {    document.querySelector('video').playbackRate = 1.50;})();
javascript: (function () {    document.querySelector('video').playbackRate = 1.75;})();
javascript: (function () {    document.querySelector('video').playbackRate = 2.00;})();
javascript: (function () {    document.querySelector('video').playbackRate = 2.50;})();
```

Sample with `getElementsByTagName("video")`:

```js
javascript: (function () {    document.getElementsByTagName("video")[0].playbackRate = 1.00;})();
javascript: (function () {    document.getElementsByTagName("video")[0].playbackRate = 1.50;})();
javascript: (function () {    document.getElementsByTagName("video")[0].playbackRate = 1.75;})();
javascript: (function () {    document.getElementsByTagName("video")[0].playbackRate = 2.00;})();
javascript: (function () {    document.getElementsByTagName("video")[0].playbackRate = 2.50;})();
```

Sample with `getElementsByTagName("audio")`:

```js
javascript: (function () {    document.getElementsByTagName("audio")[0].playbackRate = 1.00;})();
javascript: (function () {    document.getElementsByTagName("audio")[0].playbackRate = 1.50;})();
javascript: (function () {    document.getElementsByTagName("audio")[0].playbackRate = 1.75;})();
javascript: (function () {    document.getElementsByTagName("audio")[0].playbackRate = 2.00;})();
javascript: (function () {    document.getElementsByTagName("audio")[0].playbackRate = 2.50;})();
```
