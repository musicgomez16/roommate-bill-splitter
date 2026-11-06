# GitHub Basics

A beginner-friendly guide to how our group uses GitHub, and what happens to our work once it's online.

To install and run the app, see the [README](README.md). To learn how the code works, see [HOW_IT_WORKS.md](HOW_IT_WORKS.md).

---

## Part 1: The Basics

### What GitHub is

GitHub is a shared online home for code. Two things make it different from a regular cloud folder like iCloud or Google Drive:

1. **It doesn't sync by itself.** You choose when to send and receive changes.
2. **It remembers every saved version**, and who made each change.

**Git** is the tool on your computer that tracks changes. **GitHub** is the website that stores the shared copy. **GitHub Desktop** is the app that lets you use both with buttons instead of typed commands.

### The words you need

| Word | Meaning |
|---|---|
| **Repository (repo)** | A project, as Git tracks it |
| **Clone** | Download a full copy of a project to your computer |
| **Commit** | Save a snapshot of your changes **on your computer**, with a short note |
| **Push** | Send your commits **up** to GitHub |
| **Fetch** | Check GitHub for new changes, without downloading them yet |
| **Pull** | Bring other people's changes **down** to your computer |
| **origin** | Git's name for the copy on GitHub (as in "Push origin") |
| **main** | The main version of the project (as in "Commit to main") |
| **History** | The list of every commit: who, when, and what changed |
| **Conflict** | Two people changed the same lines, and Git needs you to pick which to keep |
| **Fork** | Your own separate copy of someone else's project, on your GitHub account |
| **Pull request** | A request asking a project's owner to bring your changes in |
| **Amend** | Edit your most recent commit |
| **Force push** | Replace what's on GitHub with your version (use with care) |

### Commit vs. push

- **Commit** saves your work **on your computer only**. Nobody else can see it yet.
- **Push** uploads your commits to **GitHub**. Now the group can get them.

You can commit several times and push once. Until you push, your work exists only on your computer.

### Pull vs. push

| | Direction | When |
|---|---|---|
| **Pull** | GitHub → your computer | **Before** you start working |
| **Push** | Your computer → GitHub | **After** you finish |

Pulling only adds what you're missing. It never erases your work or takes you back to an old version.

---

## Part 2: Working Together

### First-time setup (once per person)

1. Make a free account at **github.com** and accept the email invite to the project.
2. Install **GitHub Desktop** and **VS Code**.
3. Set your commit name and private email. See [Part 4: Keeping your email private](#keeping-your-email-private). Do this **before** your first commit.
4. In GitHub Desktop: **File → Clone repository** → choose the project → **Clone**.
5. **Repository → Open in Visual Studio Code**.

### Every time you work

1. **Pull:** click **Fetch origin**, then **Pull origin** if it appears.
2. **Edit** in VS Code and save.
3. **Commit:** your changed files show under **Changes**. Type a summary in the box at the bottom left (see [Writing commit summaries](#writing-commit-summaries)), then click **Commit to main**.
4. **Push:** click **Push origin**.

### Writing commit summaries

The **summary** is the short label you type in the box at the bottom left of GitHub Desktop, **before** clicking the blue **Commit to main** button. (The button's name is not the summary.)

The summary is what everyone sees in the history, so it should say **what this commit added or changed**, without anyone needing to open the files.

**How to write one:**
- Usually start with an action word: **Add**, **Fix**, **Update**, **Remove**, or **Change**
- The very first commit of a project is the exception. It's often just called something like `First version of…`
- Keep it short, about 3 to 8 words
- Describe the change, not the process

| ✅ Good | ❌ Not helpful |
|---|---|
| `First version of the website and guides` | `Commit to main` |
| `Add clear button` | `update` |
| `Fix rent input label` | `stuff` |
| `Change button color to blue` | `changes` |

There's also an optional **Description** box under the summary for extra details, if you need them.

### Fixing your last commit summary

Typo or wrong summary? You can fix your **most recent** commit:

1. In GitHub Desktop, open the **History** tab.
2. Right-click the commit → **Amend commit…**
3. Fix the summary → click **Amend last commit**.
4. **If you already pushed it**, the top button changes to **Force push origin**. Click it, then confirm.

**Force push** replaces the version on GitHub with yours. Only do it if **nobody has pulled that commit yet**. If teammates already have it, leave the summary as is and write a better one next time, because a force push would make their copy and GitHub's copy no longer match.

### When several people edit

```
Morning:   Person A pulls → edits style.css → commits → pushes
Afternoon: Person B pulls (gets A's work) → edits function.js → commits → pushes
Evening:   Person A pulls (gets B's work) → keeps going
```

Each person always starts by **pulling**, so they're working on the newest version.

### Conflicts

If two people change the **same lines** before pulling, the second person to pull gets a **conflict**. Git can't guess which version is right, so it asks you.

**To avoid conflicts:**
- Pull before you start, every time.
- Push when you finish. Don't sit on changes for days.
- Tell each other which file you're working on.

**If you get one:**
1. GitHub Desktop lists the conflicted file. Click **Open in Visual Studio Code**.
2. VS Code highlights both versions, with buttons above them: **Accept Current Change** (yours), **Accept Incoming Change** (theirs), or **Accept Both Changes**.
3. Pick one, save the file, then go back to GitHub Desktop and click **Continue merge**.
4. **Push** as usual.

If you're not sure which version to keep, ask the person who made the other change before choosing.

### Seeing who did what

On the project's GitHub page, click **Commits** (or the **History** tab in GitHub Desktop). Each entry shows **who** made it, **when**, and **exactly what changed**. Anyone with access to the project can see this.

---

## Part 3: Deleting Things

### Deleting a file

1. Delete it on your computer. GitHub Desktop shows it under **Changes** with a red minus.
2. **Changed your mind?** Right-click it → **Discard changes**, and it comes back.
3. If you **commit and push**, it disappears from the current project for everyone after they pull.
4. **It's still in the history.** Anyone with access can look back and restore it.

Git keeps old versions on purpose. That's what makes mistakes undoable.

### Deleting the project folder on your computer

Only your copy is gone. Everything you **pushed** is still on GitHub. To get it back: **File → Clone repository**.

Anything you **didn't push** is lost.

> Don't delete the hidden `.git` folder inside the project. It's what links the folder to GitHub.

### Deleting the whole repository on GitHub

**Settings → Danger Zone → Delete this repository** removes the project and its full history from GitHub, and removes everyone's invite. Treat this as permanent.

It does **not** remove copies other people already cloned or forked (see Part 4).

---

## Part 4: Sharing and Privacy

### Public vs. private

| | **Private** | **Public** |
|---|---|---|
| Who can see it | Only you and people you invite | Anyone on the internet |
| Who can clone it | Only invited people | Anyone |
| Who can fork it | Only invited people | Anyone, with one click |
| Who can change it | Only invited people | Only invited people |

Even on a public project, strangers **can't change your copy**. They can only copy it.

### Clones and forks

Both make a **full copy of the project, including its history**. The difference is where the copy lives.

| | **Clone** | **Fork** |
|---|---|---|
| Where the copy lives | On someone's **computer** | On someone's **GitHub account** |
| Used for | Working on a project you have access to | Starting your own version of someone else's project |
| Sending changes back | Push (if you're invited) | Ask the owner with a **pull request** |

**How forks are used:** on public projects, people who aren't invited fork the project, make changes in their copy, then send a **pull request**. The owner reviews it and decides whether to bring the changes in. This is how thousands of strangers contribute to open-source projects.

**Why it matters for privacy:** if a project was ever public, anyone may have cloned or forked it. **Deleting your repository doesn't delete their copies.** Once something has been public, assume it's out there for good.

### What never to upload

Because history keeps everything, assume anything you push can be seen forever by anyone with access:

- Passwords, API keys, or secret tokens
- Personal info: email, home address, phone number, ID numbers
- Private files, like tax forms or medical records

If something private gets pushed by accident, deleting the file isn't enough, because it's still in the history. Ask for help before doing anything else.

The **`.gitignore`** file lists things Git should never upload, like system files (`.DS_Store`).

### Keeping your email private

Every commit is stamped with two things:

| | Example | Where it shows |
|---|---|---|
| **Name** | `your-username` | Next to every commit in the history |
| **Email** | `you@example.com` | Hidden in each commit's details, but anyone with access can find it |

A username keeps you anonymous, but a personal email can reveal your real name and is a target for spam and fake "reset your password" emails. GitHub gives every account a **private email** to use instead. It looks like `12345678+your-username@users.noreply.github.com` and isn't connected to any inbox.

#### Global vs. local

Git can store your name and email in two places:

- **Global:** the default for every project on your computer. Set it once.
- **Local:** a setting inside one project that **overrides** global for that project only.

Set **global** and you won't need local.

#### Set it up (once)

**Step 1: Get your private email on github.com**
1. Profile picture → **Settings** → **Emails** (left side).
2. Turn on **Keep my email addresses private**. Your private address appears right below it. Copy it.
3. Turn on **Block command line pushes that expose my email**. GitHub will then refuse any push that carries your real email.

**Step 2: Put it in Git on your computer.** Choose one way:

- **GitHub Desktop:** press **Command + comma** (Mac) or **Ctrl + comma** (Windows) → **Git** → set **Name** to your username and **Email** to the private address → **Save**.
- **Terminal** (Mac: the Terminal app; Windows: Command Prompt, or the terminal in VS Code). Run these two lines, using your own username and private address:
  ```
  git config --global user.name "your-username"
  git config --global user.email "12345678+your-username@users.noreply.github.com"
  ```
  To check it: `git config --global user.email` should print the private address.

**Step 3: Check it worked.** After your next commit, open the **History** tab in GitHub Desktop and click the commit. It should show your username, with no personal email.

> The private setting on github.com can't change what's inside a commit. It can only block the push. That's why Step 2 matters: it makes sure your commits carry the private email from the start.

> Changing your email only affects **new** commits. Older commits keep the email they were made with.

---

## Quick Reference

```
Start working:   Fetch origin → Pull origin
Save your work:  write a summary → Commit to main
Share your work: Push origin
Undo a change you haven't committed: right-click it → Discard changes
Fix your last commit summary:        History → right-click → Amend commit…
```
