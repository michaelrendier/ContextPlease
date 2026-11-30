# SSH between the X1 and the Yoga over Tailscale (set up 2026-11-29, at the owner's request)

Both machines run Linux Mint 22.1 (Xia, Ubuntu noble base). Tailscale 1.104.7 from the official apt repository (key checked: Tailscale Inc. package signing key, fingerprint 2596A99EAAB33821893C0A79458CA832957F5868). Tailnet: x1-carbon 100.111.56.63, yoga 100.127.152.4.

On the X1:
- `~/.ssh/authorized_keys` (mode 600) holds ONE line: `from="100.127.152.4" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIArF+C2aonLv8/Gw9Kqs+FmxLBMO7wrN9HWvq4VDbDhL yoga-to-x1-carbon 2026-11-29` (fingerprint SHA256:1B3IogtdEMFFiV6D5Jwkg5kwRXRV75KMt5eGzQ8J6Q0, checked against the one the Yoga gave). Only the public key travels; the private key stays on the Yoga.
- `/etc/ssh/sshd_config.d/00-tailnet-hardening.conf`: PasswordAuthentication no, KbdInteractiveAuthentication no, PermitRootLogin no, AllowUsers rendier, ListenAddress 100.111.56.63 and 127.0.0.1.
- `/etc/systemd/system/ssh.service.d/10-wait-for-tailscale.conf`: sshd waits (up to 60 s) for the tailnet address at boot; restarts on failure.
- ssh.socket DISABLED and ssh.service ENABLED: socket activation ignores ListenAddress (the first attempt left sshd on 0.0.0.0 because a probe had already started the socket-activated instance; a restart was needed).
- Verified: sshd listens on 127.0.0.1:22 and 100.111.56.63:22 only; the LAN address refuses; password logins are refused (publickey only). Before: sshd listened on every interface with PasswordAuthentication yes and no firewall.

Undo: `sudo rm /etc/ssh/sshd_config.d/00-tailnet-hardening.conf /etc/systemd/system/ssh.service.d/10-wait-for-tailscale.conf; sudo systemctl daemon-reload; sudo systemctl disable --now ssh.service; sudo systemctl enable --now ssh.socket`; remove the yoga line from `~/.ssh/authorized_keys`.
