---
title: "Change video playback speed with JavaScript playbackRate"
description: "Change the playback speed of a web video from the browser console with the JavaScript playbackRate property."
date: 2023-03-03
tags: ["pages", "javascript", "video", "playback-video-speed"]
---

## javascript-video-playbackRate-speed-change

One liner JavaScript to increase, or decrease, the video playbackRate speed. Change the value in the playbackRate to your preference.

```js
document.querySelector('video').playbackRate = 2.0;
// or
document.getElementsByTagName('video')[0].playbackRate = 2.0;
```

---

## playing with timelines

The same video element has a `currentTime` property, in seconds. Use it to jump around the video.

```js
const video = document.querySelector('video');
video.currentTime += 30;                 // skip forward 30 seconds
video.currentTime -= 10;                 // go back 10 seconds
video.currentTime = video.duration / 2;  // jump to the middle
```

This only finds a video that is part of the page itself. For a video inside an `<iframe>`, first select that frame in the console of the developer tools.

---
