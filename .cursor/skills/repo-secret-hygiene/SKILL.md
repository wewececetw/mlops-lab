---
name: repo-secret-hygiene
description: >-
  禁止把真實姓名、token、.env、私鑰推進 git。Use when git add、commit、push、
  stage、機敏、個資、姓名、secret、清歷史、開新課填 handoff／README。
---

# Repo 機敏／個資衛生

**本課副本。** Canonical：`wewececetw/dotfiles` `skills/common/repo-secret-hygiene`（三台 `./install.sh`）。

## 絕對不要進 git

- **真實姓名**（README／handoff／teacher skill）→「學生」或暱稱
- `.env`、密碼／token／API key（`.env.example` 只留空鍵名）
- 私鑰、`credentials*`、真值形態 `ghp_`／`sk-`／`AKIA`／`BEGIN PRIVATE KEY`

## stage／commit 前

掃本次 stage 檔；命中先停。要清歷史：`git filter-repo` +（使用者同意後）`push --force-with-lease`。  
搭配 `git-commit-hygiene`。
