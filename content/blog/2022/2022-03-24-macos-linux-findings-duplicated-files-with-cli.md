---
title: Finding duplicated files using command line CLI in Linux MacOS Ubuntu
description: "CLI method for finding duplicate files on macOS and Linux using find, shasum, sort, and uniq."
date: 2022-03-24
topics: [linux]
tags: ["macos", "linux", "cli", "script", "command-line"]
aliases:
  - "/blog/2022/03/24/macos-linux-findings-duplicated-files-with-cli/"
  - "/macos/linux/cli/finding-duplicated-files-using-command-line-cli-in-linux-macos-ubuntu/"
---

An easy way to find duplicated files in a folder or on the whole disk

`find . -type f -name "*" -print0  | xargs -0 -I {} shasum -a 256 {}`


Of course, output the above command to a file, `cut -f 1`, then `sort` and pipe it into `uniq -c` to count duplicates

`find . -type f -name "*.JPG" -print0  | xargs -0 -I {} shasum -a 256 {} > finding-duplicates.txt`

`cat finding-duplicates.txt | cut -f 1 -d ' ' | sort | uniq -c | sort -rn | head -n10`

`grep 30848de6dba6f90bef4027fbf97a66dcc6f1f2eb3e8a6e47f0e9ce3fc411ce79 finding-duplicates.txt`

Of course, we can now automate this to keep the first file but move the duplicates into a backup folder before deleting them.


Example of my output on a folder with old photos that got duplicated over time... some photos are now 6x duplicated... time to automate tidying up!

![Terminal output listing duplicated photo files](/assets/images/2022-06-15-duplicated-photos.webp)


Happy learning,

Antonio Feijao
