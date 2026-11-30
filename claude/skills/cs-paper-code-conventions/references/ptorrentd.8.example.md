# ptorrentd(8): a worked example of the plain-English manual page style

(Written 2026-11-30 as the model for any tool in this project. The structure is the one real manual pages use; the wording is for a reader who is not in the field.)

## NAME

ptorrentd - the program that runs PTorrent on your computer

## SYNOPSIS

    python -m ptorrentd [--engine DIR] [--port N] [--create-dir] [--token-file FILE] [--keep-token]

## DESCRIPTION

PTorrent finds, fetches and shares research data. It needs a small program running on your own computer to do the work. That program is ptorrentd. You do not talk to it directly. You open a web page in your browser, and the page talks to ptorrentd.

ptorrentd keeps everything in one folder, called the engine folder. It is usually ~/.ptorrent. Your settings, your profile and your list of jobs all live there. ptorrentd only listens on your own computer. Nobody else on the network can reach it unless you turn that on.

When ptorrentd starts, it makes a token. A token is a long random password for that one run. You need it to open the web page. ptorrentd prints the address with the token on the end:

    http://127.0.0.1:8801/#token=abc123

Open that address in your browser. The page remembers the token for that tab and removes it from the address bar. If you see "missing or wrong session token", the token is old. Start again from the address ptorrentd printed.

If the engine folder does not exist, ptorrentd stops and tells you. It will not make the folder unless you say so with --create-dir.

## OPTIONS

`--engine DIR`
: The engine folder. The default is ~/.ptorrent.

`--port N`
: The port to listen on. The default is 8801.

`--create-dir`
: Allow ptorrentd to make the engine folder if it is not there. Without this, a missing folder is an error.

`--token-file FILE`
: Write the token to FILE instead of printing it. The file can only be read by you.

`--keep-token`
: Use the token that is already in --token-file. Without this, every start makes a new one, and old browser tabs stop working.

## EXIT STATUS

0
: ptorrentd was stopped normally.

non-zero
: It could not start. The message says why, for example that the folder is missing or the port is already in use.

## FILES

`~/.ptorrent/ptorrent.settings`
: Your display settings. A copy of the defaults, ptorrent.settings.default, sits beside it and is used if this file is deleted.

`~/.ptorrent/profile.settings`
: Your profile.

`~/.ptorrent/outbox/`
: Emails waiting to be sent, and emails already sent.

## ENVIRONMENT

`PTOL_MAIL_FROM`
: The address that introduction emails come from. Without it, emails wait in the outbox and are not sent.

## BUGS

A daemon that stops while a job is running puts that job on hold. Start the job again and it carries on from where it stopped.

## SEE ALSO

The manual in README.md, and the page for each option in the web app's Help.
