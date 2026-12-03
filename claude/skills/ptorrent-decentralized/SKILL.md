---
name: yoga-ptorrent-decentralized
description: The decentralized .ptorrent seeding and download service - how BitTorrent finds peers and serves files with no central server (BEPs and Transmission 4.0.5 source), altered for PTorrent. Load before any work on PTorrent seeds, peers, discovery, catalogs, search, downloading from other users, ports/NAT, or the Pages app's view of other machines.
---

# Decentralized .ptorrent service

Tags: **[CODY]** his requirement · **[BEP n]** read in that spec · **[TR file]** read in Transmission 4.0.5 `libtransmission/` · **[PT]** read in PTorrent · **[PROPOSED]** my design, NOT approved.
Read the source before extending a claim. Do not fill a gap with a guess; say it is a gap.

## 0. The requirement
- [CODY] Researchers seed evaluation data, corpus collections and training sets. This is the point of the program.
- [CODY] ANY anonymous user can see what seeds exist, on which machines whose daemons are actively providing data: a searchable listing of all devices online and seeding. Anonymous users download publicly available seeds.
- [CODY] A torrent-like service with no central server. "This is going to have little to do with swarm piece swapping."
- [CODY] Email is the primary identifier of users (names collide).
- [CODY] Two independent users must see each other's seeds; for now both run on their own localhost. The X1 is deliberately not linked to his account.
- A viewer WITHOUT a User Profile with a verified ORCID can see a profile but NO contact information. They may ATTEMPT to speak to that person through the internal chat.
- Internal chat is part of the decentralized service, as are ORCID verification and the related identity machinery.
- Core of the work: FIND who is online, LIST what they seed, DOWNLOAD it from them.

## 0b. Rulings (Cody, 2026-12-02/03): these override anything below
- **ORCID VERIFICATION COMES FROM ORCID. Official ORCID verification only**: ORCID's own OAuth/OpenID sign-in and its signed ID token (ORCID's record for the verified email). "The iD exists" is NOT verification: `identity.verify_public()` must never grant VERIFIED. Only after official verification: the ORCID icon and access to ORCID-gated communication.
- Email verification is in house. Icons near the online light: envelope if email verified, ORCID icon if ORCID verified; absent otherwise.
- Verified-ORCID researchers see the contact fields other online users chose to share, without being friends.
- Public seeds/data with no password need NO identity and no interaction: anonymity is the point. This is research data for researchers and students.
- "Message requests": anonymous people may send one single message, up to 500 characters.
- Fake profiles and bots are a LATER project. Do not argue them into this design.

## 1. How BitTorrent does it
**Content identity.** Info-hash = SHA-1 of the bencoded `info` dict [BEP 3]; v2 uses SHA-256 and a per-file merkle root of 16 KiB blocks, so identical files have the same root [BEP 52]. A magnet link carries the hash (+ optional name, tracker, `x.pe` peer address); the metadata is then fetched from peers in 16 KiB blocks and checked against the hash [BEP 9].

**Finding peers.** Four ways [BEP 27]: tracker, DHT, PEX, local discovery.
- Tracker: a server holding who is in a swarm; announce `started/completed/stopped` and periodically [BEP 3]; compact 6-byte peers [BEP 23]; tiers [BEP 12]; bulk counts by "scrape" [BEP 48]. Never holds file data. Transmission default announce interval 10 min, scrape 30 min [TR announcer.cc].
- DHT [BEP 5]: Kademlia over UDP; `ping, find_node, get_peers, announce_peer`; announce needs a token tied to the caller's IP (secret rotates 5 min, valid 10); node good if heard within 15 min; buckets of 8; routing table saved between runs.
- Bootstrap: a new node knows nobody. Sources: saved table, a bootstrap file, a torrent's `nodes` key, peers already met, a well-known host. Transmission loads `dht.dat`, then `dht.bootstrap`, then `dht.transmissionbt.com:6881`; pings 8 quickly then slows (2 s, 15 s, 40 s) to spare bootstrap nodes; saves only if the table is healthy [TR tr-dht.cc]. BEP 5 asks clients NOT to hard-add `router.bittorrent.com`.
- PEX [BEP 11]: connected peers exchange `added`/`dropped`; only successfully connected peers are passed on; every added one must later be dropped; at most 1 message/min and 50 entries; treat as untrusted (poisoning, DDoS reflection): do not take all candidates from one source. Transmission sends every 90 s, diffed against the last list [TR peer-msgs.cc]. Useless from a cold start.
- Local discovery [BEP 14]: UDP multicast 239.192.152.143:6771 (v6 [ff15::efc0:988f]:6771), `BT-SEARCH * HTTP/1.1` with Port, Infohash, cookie (ignore own); about every 5 min, never more than 1/min, <=1400 bytes. Transmission: TTL 1, 1 min timer, re-announce a torrent every 240 s, incoming rate capped [TR tr-lpd.cc].
- Private flag: only the tracker may name peers; DHT/PEX/LSD forbidden [BEP 27].

**Search.** None of the four searches by name or keyword: they start from a known hash. Listing/searching torrents is done by an INDEX, which is distinct from a tracker [BitComet wiki].

**Reachability.** Transmission maps its port with NAT-PMP and UPnP and renews at half the lease [TR port-forwarding*.cc]. Hole punching: a third peer connected to both sends each the other's endpoint, then uTP both ways [BEP 55, BEP 29 = uTP, not read].

**Transfer (background only).** Handshake carries info-hash + peer id; fixed pieces, 16 KiB block requests, each piece hash-checked; choke/unchoke every 10 s with one optimistic slot [BEP 3]; extensions negotiated by name [BEP 10]; Transmission prefers pieces nearest completion, then priority, then random salt; 2 peers per block only in endgame [TR peer-mgr-wishlist.cc].

## 2. What PTorrent has now
- [PT] Artifacts are identified by SHA-256 `file_hash`, with name, kind, size, TLP, job (`core/python/ptorrent_core/artifacts.py`).
- [PT] `Engine.seed()` writes a SEED custody record and sets SEEDING. TLP:RED never; some markings need a VERIFIED identity. It serves nothing to anyone.
- [PT] `/peer/<call>`: request, accept, presence, contact, message, unfriend. No catalog, no file transfer (`releases/web/ptorrentd/peers.py`). Peer replies are capped at 1 MB by the transport.
- [PT] `/api/files/<hash>` needs the session token or a device credential.
- [PT] Binds 127.0.0.1; an optional Tailscale listener exposes the WHOLE app (token-guarded).
- [PT] Email verification by mailed one-time link + ORCID public-email cross-check (`emailverify.py`). Local delivery only so far tested.
- [PT] `distribution.seed_listing` is `off` by default and is the content author's ceiling on live-seed advertising; `trackers` holds BitTorrent URLs (`spec/ptorrent-format-v1.2.md` §3). **Conflicts with §0 unless the new catalog is defined separately or the default changes: ASK.**
- [PT] `spec/ptorrent-chain-v1.md` has ANNOUNCE/SEED/UNSEED, `get_seeders`, and lists DHT peer discovery as future work.
- [PT] Bug: `Engine.seed()` with listing on writes SEED_LISTED for EVERY phonebook entry.

## 2b. Identity, ORCID, profile, chat: what exists
**Two different things are both called VERIFIED:**
- [PT] `releases/web/ptorrentd/orcid_login.py`: OAuth authorization-code sign-in with the researcher's OWN ORCID client; stored `method: orcid_oauth`; access token discarded; kept in `profile/identity.json`, which the profile form cannot write. This proves control of the iD, TO THIS DAEMON ONLY.
- [PT] `core/python/ptorrent_core/identity.py` `verify_public()`: marks VERIFIED after the iD resolves on pub.orcid.org (`method: public_api`). Anyone can type someone else's iD: it proves the record exists, not control. The core capability gate (contact fields, seeding above CLEAR, voting, Level 3) uses this identity. **A hole: must not count as verified between machines.**
- [PT] Nothing today proves a verified iD to ANOTHER daemon: a peer's ORCID is treated as a claim (`peers.py`).
- [ORCID, read from orcid.org/.well-known/openid-configuration 2026-12-02] issuer https://orcid.org, scope `openid`, ID tokens signed RS256, public keys at /oauth/jwks. [PROPOSED, UNTESTED] a daemon shows an ORCID-signed ID token bound to its signing key (nonce = key fingerprint) that any peer verifies itself, with no server. To establish first from ORCID's documentation and a real sign-in: nonce is returned, token lifetime, and how to check `aud` when every researcher has their own client id.

**Profile.** [PT] `profile.py`: only email is required; `public_view()` = fields marked public, never contact fields; `verified_view()` adds the contact fields the owner ticked. No code serves `verified_view()` to a peer yet. Email proof: `emailverify.py` (mailed one-time link, 24 h; ORCID public-email cross-check).

**Visibility rule** [CODY + existing code]:
| viewer | sees | may |
|---|---|---|
| no profile with verified ORCID (incl. anonymous) | public profile, public seeds; NO contact info | download public seeds; attempt internal chat |
| verified ORCID | the above + contact fields the owner ticked to share | the above |
Follow the ORCID ID token pathway: the viewer's daemon presents the ORCID-signed token and the owner's daemon checks it against ORCID's keys (not yet built; token example lifetime 600 s).

**Chat.** [PT] `peers.py`: daemon to daemon, no relay; Ed25519 signatures, X25519 + AES-256-GCM; keys pinned at friend approval; text only, 4000 chars; unreachable messages queued 14 days then EXPIRED; no forward secrecy; plain-text logs on each side. Presence ONLINE/PASSIVE/OFFLINE (`presence.py`). **Only approved friends can send** (unknown key 401); a request needs the sender to have an email and an address.
[PROPOSED] a "chat attempt" call open to non-friends: signed by the sender's daemon key, so it needs no email; lands in a requests tray the owner accepts, ignores or blocks; nothing else opens until accepted; rate, size and queue caps (existing: 30 requests/10 min, 100 waiting). Both sides must be reachable or the reply cannot arrive (NAT, section 3).

## 3. BitTorrent altered for .ptorrent [PROPOSED]
| BitTorrent | .ptorrenting |
|---|---|
| info-hash | artifact `file_hash` (SHA-256) |
| swarm of one torrent | not central: each daemon is a provider of its own list |
| tracker / index website | no server: every daemon keeps a merged index of the catalogs it has fetched |
| announce started/stopped | catalog entry appears on SEEDING, goes on UNSEED |
| PEX added/dropped | exchange of daemon addresses, same limits and distrust rules |
| LSD multicast | LAN announce of daemon address (own packet, not BT-SEARCH) |
| DHT bootstrap file / known host | saved daemon list + a published starter list |
| pieces from many peers | resumable ranged download from one provider, whole-file hash checked |
| NAT-PMP/UPnP, hole punch | same need; not built |

Parts: (0) public profile call returning `public_view()` only; chat attempts; peer-checkable ORCID proof. Then (1) public unsigned catalog: SEEDING + TLP:CLEAR only; (2) public ranged download of exactly those hashes; (3) daemon exchange with expiry of silent daemons; (4) keyword search over the local merged index; (5) first contact: LAN announce, starter list, add by address; (6) a public listener serving ONLY the public calls, never `/api`; (7) rate and size limits on anonymous callers; (8) the downloader records custody and respects TLP/disclosure holds.
Whether to join the real Mainline DHT, or run our own, is OPEN.

**Pages app.** A web page cannot take part as a daemon; it shows what the viewer's own daemon collected. `/peer` sends no CORS headers [PT].

**Localhost.** 127.0.0.1 never leaves a machine. Two machines need a LAN or Tailscale address between daemons; each user still browses on localhost. Two daemons on one machine with separate `--engine` and `--port` can test the logic.

## 4. Open decisions (ASK, do not choose)
1. DECIDED 2026-12-02: unverified viewers get the profile without contact information (so no email). Still open: what distinguishes two users with the same name for such a viewer (proposed: daemon key fingerprint, plus ORCID iD if the owner made it public).
2. `seed_listing` default versus §0.
3. Is email verification required to seed, or only for the mark.
4. "ONLY other users' seeds" on Pages: a page, or the whole app.

## 5. Rules for this work
- Test with two real daemon processes; include a negative control (non-CLEAR, unseeded, wrong hash must be refused).
- Transmission is GPL-2.0/3.0; PTorrent core is LGPL-3.0-or-later: take the behaviour, do not copy code.
- Sources and what was not read: `ContextPlease/claude/references/decentralized_torrenting/SOURCES.md`.
