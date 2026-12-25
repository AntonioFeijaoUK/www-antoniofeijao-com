---
title: "Useful .vimrc options"
description: "Practical .vimrc configuration notes covering useful Vim options, editor behaviour tweaks, and customisation tips for daily terminal editing."
date: 2019-09-15
lastmod: 2026-12-25
topics: [linux]
tags: ["linux", "coding", "vim"]
aliases:
  - "/blog/2019/09/15/vimrc-file/"
  - "/linux/coding/vim-and-vimrc-file-options/"
---

vimrc file options

`vimrc` file options

- Remember, if you are using a `colorscheme`, you need to download that scheme. For example, check the link for
`happy_hacking`. The active one below is `yozakura`; without it, vim shows a "Cannot find color scheme" error

- If you use this `.vimrc` suggestion file, it enables `mouse` support in vim, so selecting text with the mouse starts `visual` mode.

- Basic commands in `visual mode` are:
    - `y` to `copy` the selection (`shift+y` copies whole lines)
    - `p` to `paste` after the cursor (`shift+p` pastes before it)


- Below, a suggestion for the file `.vimrc` ...

```sh

""" read first from this file
""" from " Website: https://github.com/yorickpeterse/happy_hacking.vim
"colorscheme happy_hacking
colorscheme yozakura

""" then apply personalisations
filetype off

"highlight clear

filetype plugin indent on " Filetype auto-detection
syntax on " Syntax highlighting

"set background=dark


""" set UTF-8 encoding
set encoding=utf-8
set fenc=utf-8
set termencoding=utf-8
""" disable vi compatibility (emulation of old bugs)
set nocompatible
""" use indentation of previous line
set autoindent
""" use intelligent indentation for C
"set smartindent
""" configure tabwidth and insert spaces instead of tabs
set tabstop=4        " tab width is 4 spaces
set shiftwidth=4     " indent also with 4 spaces
set expandtab        " expand tabs to spaces
""" wrap lines at 120 chars. 80 is somewhat antiquated with nowadays displays.
set textwidth=120
""" use 256 colours
set t_Co=256
"syntax on
""" colorscheme wombat256
""" turn line numbers on
set number
""" highlight matching braces
set showmatch
""" intelligent comments

set softtabstop=4
set showcmd
set showmatch
set incsearch
set hlsearch

set hidden

"if has('termguicolors')
"    set termguicolors
"endif

set mouse=a

""" https://gist.github.com/benjiao/08432d1377e768c2c4e9

" Use case insensitive search
set ignorecase
set smartcase

" Display cursor position
set ruler

" Prompt to save file on exit
set confirm

" Disable beep
set visualbell

" Highlight cursor line
set cursorline

```
