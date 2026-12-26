---
title: "AWS userInfo cookie extract account and username or role information"
description: "Technique for extracting AWS console userInfo cookie data to display account and role context in custom browser workflows."
date: 2023-07-04
topics: [aws]
tags: ["aws", "authentication", "cookie", "userinfo", "role", "iam"]
aliases:
  - "/blog/2023/07/04/aws-cookie-userinfo-extract-info/"
  - "/aws/authentication/cookie/aws-userinfo-cookie-extra-account-and-username-or-role-information/"
---

AWS Console information. Reading the `userInfo` cookie information to display, alert, or anything else you want.  
For example, include a banner on your AWS console that highlights when you log in with the "AWS Administrator" role.  
This can then be used in various applications.

---

## sample code that "grabs" the `userInfo` and creates an alert

```javascript
javascript:(function () {
    function fullDecode (input) {
        let decoded = decodeURIComponent(input);
        return (decoded == input ? decoded : fullDecode(decoded))
    };
    let userInfo = document.cookie.replace(/(?:(?:^|.*;\s*)aws-userInfo\s*\=\s*([^;]*).*$)|^.*$/, "$1");
    alert(JSON.stringify(JSON.parse(fullDecode(userInfo)), null, 4))
})();
```

_source code <https://gist.github.com/ajkerrigan/0e2348d4ed960409b462e8aaca230d36>_

---

## sample code that "grabs" the `userInfo` and outputs in the console

```js
let userInfo = document.cookie.replace(/(?:(?:^|.*;\s*)aws-userInfo\s*\=\s*([^;]*).*$)|^.*$/, "$1");
let decoded = decodeURIComponent(userInfo);
JSON.stringify(JSON.parse(decoded), null, 1);
```

---

TBC...

---

Happy learning,

[Antonio Feijao UK](https://www.antoniofeijao.com)
