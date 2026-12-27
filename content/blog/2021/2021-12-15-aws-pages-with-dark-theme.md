---
title: "AWS pages with dark-theme feature"
description: "Tip for enabling AWS website dark theme via browser cookie settings, including simple test instructions."
date: 2021-12-15
lastmod: 2026-12-25
topics: [aws]
tags: ["aws", "javascript", "themes", "css", "html"]
aliases:
  - "/blog/2021/12/15/aws-pages-with-dark-theme/"
  - "/aws/javascript/aws-pages-with-dark-theme-feature/"
---

Have you tried the AWS dark theme feature with cookie named `awsc-color-theme`?

Still a work in progress from AWS but looks pretty good already, and if you prefer darker pages, I think you will like this tip.

To try this feature, on your browser do the following:

Open the browser **Developer-Tools** *(right-click then Inspect, or F12 or fn+F12 for macOS)*,  
go to **Application**, then **Storage**, then **Cookies**, choose the available cookie.

At the end of the list that opens, double click after the last row to create a new cookie entry.

In this new cookie entry

add the "Name" as `awsc-color-theme` <-- !! "awsc-", not just "aws-"

add "Value" as `dark`,

and finally "Domain" as `.amazon.com` (leave "Path" as `/`).

Then refresh the page.

> [!NOTE]
> Update, December 2026: the cookie is no longer needed. AWS [added dark mode to the console settings in October 2022](https://aws.amazon.com/about-aws/whats-new/2022/10/dark-mode-support-aws-management-console): see [Visual mode](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/visual-mode-unified-settings.html).

---

## creating the awsc-color-theme cookie entry

`awsc-color-theme`, `dark`, `.amazon.com`
 
![00-awsc-color-theme-cookies.png](/assets/images/00-awsc-color-theme-cookies.png)

---

## before the awsc-color-theme cookie entry

![01-awsc-color-theme-s3-light.webp](/assets/images/01-awsc-color-theme-s3-light.webp)

---

## after the awsc-color-theme cookie entry

![02-awsc-color-theme-s3-dark.webp](/assets/images/02-awsc-color-theme-s3-dark.webp)


---

## Credits

I first found out about this feature from [barney_parker](https://twitter.com/barney_parker),

then I found it here <https://twitter.com/rpadovani93/status/1419583500290859008>

---

Happy learning!

[Antonio Feijao UK](https://www.antoniofeijao.com/)
