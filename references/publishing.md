# Publishing through LinkedIn's official API

The main way to publish without copying text between Claude and LinkedIn. The script publishes public,
text-only posts. Pasting by hand still works if you skip this setup.

## Set up once
1. Create an app at https://www.linkedin.com/developers/apps. LinkedIn may ask you to link a company Page;
   use one you control, not your employer's, unless they agree.
2. On the app's Products tab, add **Share on LinkedIn** and **Sign In with LinkedIn using OpenID Connect**.
3. In the developer portal's OAuth token tool, create a token with `openid`, `profile` and
   `w_member_social`. Keep it in a password manager. By default it lasts 60 days.

Never paste the token into a chat or a file. Revoke it if it leaks.

## Test without publishing
Run `python3 <plugin>/scripts/publish.py --test`. It reads your account name and publishes nothing. It
cannot confirm permission to post; only a real post can. You can delete a post on LinkedIn from its
**...** menu, but people may see it first.

## Publish
Run `python3 <plugin>/scripts/publish.py <draft>` in your own terminal. Read the text shown, type
`PUBLISH`, then paste the token. It is hidden and not stored.

If the script reports no clear answer, look at your profile before trying again, to avoid a duplicate.

## Not supported
Editing a profile, sending messages, reading your feed or past posts, and images. The script does not
do these, and LinkedIn does not offer ordinary apps general access to profiles, feeds or messages.
