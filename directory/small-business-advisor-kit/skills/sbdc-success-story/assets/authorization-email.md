# authorization-email template

The HTML below is the `authorization-email.html` template as text. Fill the `{placeholders}` and paste the result as the email body.

```html
<div style="margin:0;padding:0;background-color:#f7f8f9;">
<table bgcolor="#f7f8f9" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#f7f8f9;">
<tr><td align="center" style="padding:24px 12px;">
<table bgcolor="#ffffff" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;background-color:#ffffff;border:1px solid #e2e4e7;border-radius:10px;overflow:hidden;font-family:Arial,'Helvetica Neue',Helvetica,sans-serif;color:#313438;">

<tr><td bgcolor="#ffffff" align="center" style="padding:28px 24px 22px 24px;background-color:#ffffff;">
<img src="cid:{{LOGO_CID}}" width="140" alt="America's SBDC Maryland" style="display:block;width:140px;height:auto;border:0;">
</td></tr>

<tr><td bgcolor="#d11142" style="background-color:#d11142;padding:11px 24px;text-align:center;">
<span style="font-family:'Archivo','Helvetica Neue',Arial,sans-serif;font-size:14px;line-height:21px;font-weight:700;letter-spacing:0.12em;color:#ffffff;">CLIENT SUCCESS STORY</span>
</td></tr>

<tr><td bgcolor="#002d62" style="background-color:#002d62;padding:36px 28px;text-align:center;">
<div style="font-family:'Archivo','Helvetica Neue',Arial,sans-serif;font-size:30px;line-height:36px;font-weight:900;letter-spacing:-0.02em;color:#ffffff;">Congratulations, {{CLIENT_FIRST_NAME}}.</div>
<div style="font-size:18px;line-height:27px;color:#c6d4e6;padding-top:12px;">{{BUSINESS_NAME}} has been selected for a Maryland SBDC Client Success Story &mdash; the highest recognition we give a client.</div>
</td></tr>

<tr><td style="padding:32px 28px 8px 28px;">
<div style="font-size:17px;line-height:26px;color:#313438;">Before we share your story, we need your approval. It takes about a minute.</div>
</td></tr>

<tr><td style="padding:12px 28px 4px 28px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td align="center" bgcolor="#d11142" style="padding:0;background-color:#d11142;border-radius:6px;">
<a href="{{APPROVE_MAILTO}}" style="display:block;background-color:#d11142;color:#ffffff;text-decoration:none;font-size:18px;line-height:24px;font-weight:700;padding:16px 20px;border-radius:6px;">Approve my story</a>
</td></tr>
<tr><td style="height:12px;line-height:12px;font-size:12px;">&nbsp;</td></tr>
<tr><td align="center" bgcolor="#ffffff" style="padding:0;">
<a href="{{CHANGES_MAILTO}}" style="display:block;background-color:#ffffff;color:#002d62;text-decoration:none;font-size:17px;line-height:22px;font-weight:700;padding:14px 20px;border:2px solid #002d62;border-radius:6px;">Request changes</a>
</td></tr>
</table>
<div style="font-size:14px;line-height:22px;color:#6a6d71;padding-top:12px;text-align:center;">Each button opens an email to me. Add your full name and the date, then press Send. Button not working? Just reply with &ldquo;APPROVED,&rdquo; your full name, and the date.</div>
</td></tr>

<tr><td style="padding:36px 28px 8px 28px;">
<div style="font-family:'Archivo','Helvetica Neue',Arial,sans-serif;font-size:14px;line-height:21px;font-weight:700;letter-spacing:0.12em;color:#d11142;">YOUR STORY</div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:8px 0 16px 0;"><tr><td width="48" height="4" bgcolor="#d11142" style="width:48px;height:4px;line-height:4px;font-size:4px;background-color:#d11142;">&nbsp;</td></tr></table>
<div style="font-family:'Archivo','Helvetica Neue',Arial,sans-serif;font-size:22px;line-height:27px;font-weight:700;color:#002d62;">{{STORY_TITLE}}</div>
<div style="font-size:14px;line-height:21px;color:#6a6d71;padding-top:6px;">Draft dated {{DRAFT_DATE_LONG}}</div>
</td></tr>

<tr><td style="padding:12px 28px 4px 28px;font-size:17px;line-height:28px;color:#313438;">
{{STORY_PARAGRAPHS}}
</td></tr>

{{QUOTE_BLOCK}}

<tr><td style="padding:0 28px 28px 28px;">
<table bgcolor="#f7f8f9" role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#f7f8f9;border:1px solid #e2e4e7;border-radius:10px;">
<tr><td style="padding:22px 24px;font-size:15px;line-height:24px;color:#313438;">
<div style="font-family:'Archivo','Helvetica Neue',Arial,sans-serif;font-size:14px;line-height:21px;font-weight:700;letter-spacing:0.12em;color:#002d62;padding-bottom:12px;">PUBLICITY RELEASE</div>
{{RELEASE_PARAGRAPHS}}
<p style="margin:0;font-weight:700;color:#002d62;">Approving your story with your full name and the date means you agree to this Publicity Release.</p>
</td></tr>
</table>
</td></tr>

<tr><td style="padding:0 28px 32px 28px;font-size:16px;line-height:24px;color:#313438;">
<p style="margin:0 0 16px 0;">Thank you for letting us be part of your story. Questions? Just reply to this email.</p>
<p style="margin:0;"><span style="font-weight:700;color:#002d62;">{{COUNSELOR_NAME}}</span><br>{{COUNSELOR_TITLE}}<br>Maryland Small Business Development Center<br>{{COUNSELOR_EMAIL}}</p>
</td></tr>

<tr><td bgcolor="#002d62" style="background-color:#002d62;padding:20px 28px;font-size:12px;line-height:18px;color:#c6d4e6;">
Funded in part through a Cooperative Agreement with the U.S. Small Business Administration. All opinions, conclusions, and/or recommendations expressed herein are those of the author(s) and do not necessarily reflect the views of the SBA.
</td></tr>

</table>
</td></tr>
</table>
</div>
```
