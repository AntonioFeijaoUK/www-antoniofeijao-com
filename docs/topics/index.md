---
title: Topics
permalink: /topics/
description: "Articles by Antonio Feijao UK grouped by topic: AI security, AWS, security practice, Linux, Raspberry Pi, Python and Bitcoin."
---

{% for t in site.data.topics %}{% assign list = site.posts | where: "topic", t.key %}
<h2 id="{{ t.key }}">{{ t.title }}</h2>

{{ t.description }}

{% include item-list.html items=list %}
{% endfor %}

## More sections

- [Cyber](/cyber/): cyber security news summaries from early 2025.
- [Crypto](/crypto/): Bitcoin and cryptography learning notes.
- [Reference pages](/pages/): study notes, links and checklists.
