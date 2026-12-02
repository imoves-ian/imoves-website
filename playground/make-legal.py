#!/usr/bin/env python3
"""Build the two legal pages in the Playground: /privacy-policy/ and /terms-and-conditions/.

    python3 playground/make-legal.py

Drafts for Ian's review (2 Dec 2026), from the published September 2026 versions on `main`, updated
for the move from Quickbase to Cloudflare and Supabase and for current UK law. The review, the list
of facts still to confirm, the change register and the internal actions are in the Claude Project
doc "Legal pages review - Privacy Policy and Terms (2 Dec 2026)".

Every statement that has not been confirmed is a [placeholder], so neither page can go to staging
until each one is resolved. Wording marked "Proposed change for approval" changes the September 2026
position and needs Ian's yes before the marker is removed.

Same addresses as today. Titles are kept from the live pages; the live meta descriptions still name
the old company (imovesdance uk ltd), so new ones are drafted for the SEO Manager. Both pages stay
noindex, as they are on the live site.
"""
import os
import shared as S
from legal_markup import md

HERE = os.path.dirname(os.path.abspath(__file__))
REVISED = 'Revised [December 2026: set the date on approval]'
DRAFT = ('<p><strong>Draft for review (2 December 2026).</strong> Highlighted items are facts still to '
         'confirm or changes still to approve. This notice and every highlight must go before the page can '
         'move to staging. <mark class="ph">[Remove this notice before staging]</mark></p>')
PRIVACY_EMAIL = 'ian@imoves.com'

# =====================================================================================================
# PRIVACY POLICY
# =====================================================================================================
P_INTRO = md('''
This policy explains how imoves active education ltd ("imoves", "we", "us") uses personal information when you visit our website, contact us, buy or manage a subscription, attend our training or use the imoves platform. It is written for teachers, school leaders, school business managers and data protection officers.
''').replace('<p>', '<p class="legal-intro">', 1)

P_SUMMARY = '<div class="legal-summary"><h2>The short version</h2>' + md('''
- The imoves platform is for teachers and school staff. Pupils do not have accounts, and schools do not need to give us pupils' names or any other pupil information.
- When a school or trust sets up staff accounts, the school or trust decides how that information is used and we act on its behalf. For our own sales, billing and marketing, we make those decisions ourselves.
- We use a small number of trusted suppliers to run our website and platform, including Cloudflare and Supabase.
- We do not sell personal information.
- You can contact us about your information at any time: {ian@imoves.com>>mailto:ian@imoves.com}.
''') + '</div>'

PRIVACY = [
('who-we-are', 'Who we are', md('''
imoves active education ltd trades as imoves. We are registered in England and Wales under company number 07234665. Our registered office is 109 Rustlings Road, Sheffield, S11 7AB.

We are registered with the Information Commissioner's Office (ICO), registration number [ICO registration number to confirm].

Our privacy contact is Ian Pickles. Email {ian@imoves.com>>mailto:ian@imoves.com} or write to the address above.
''')),

('our-roles', 'Our two roles', md('''
Data protection law gives different responsibilities to a **controller**, which decides why and how personal information is used, and a **processor**, which uses it on a controller's behalf. Depending on the activity, imoves can be either.

| What we are doing | Our role |
| Running our website, answering enquiries and arranging demos | Controller |
| Free trials that a teacher starts for themselves [confirm how trials are set up on the new platform] | Controller |
| Quotes, orders, invoices, renewals, contracts and recovering unpaid fees | Controller |
| Individual teacher subscriptions that a teacher buys for themselves | Controller |
| Our customer records, service messages and marketing | Controller |
| Training and CPD bookings | Controller |
| Keeping our systems secure, preventing misuse and dealing with legal claims | Controller |
| Staff accounts that a school or trust provides or manages under its subscription, and the usage reports we give that school or trust | Processor for the school or trust |
| Improving our resources from platform usage [confirm whether we do this, and whether the information is aggregated or de-identified first] | Controller |

The same person can fall under both roles. For example, a teacher's account on a school subscription is held for the school, while the same teacher's name on an invoice is part of our own business records.

When we act as a processor, we use the information only on the school's or trust's documented instructions, as set out in our {Terms and Conditions>>/terms-and-conditions/} and the imoves UK GDPR Data Processing Addendum [where schools can read the Data Processing Addendum: to confirm]. The school or trust decides the lawful basis for that processing and tells its staff about it. If you have a question about how your school uses your account, please ask your school first.
''')),

('information', 'Information we collect', md('''
### If you visit our website
- your IP address, browser and device type, and the pages you visit;
- technical and security logs kept by our hosting provider (see section 9);
- with your consent, information collected by analytics and advertising cookies (see section 11).

### If you contact us, book a demo or buy from us
- your name, school, trust or organisation, and job title or role;
- your work email address, telephone number and other business contact details;
- what you ask us and our replies, including notes of calls and meetings;
- order, invoice, purchase order, payment and renewal records.

We do not see or keep full card numbers. Card payments are handled by our payment provider [payment provider to confirm].

### If you use the imoves platform
- your name, school or trust, role and work email address;
- your user ID, account status and permissions (for example, whether you are a school administrator);
- your password, which is stored only in a protected (hashed) form that we cannot read [confirm for the new platform];
- when you sign in, and which lessons and resources you view and use;
- technical information such as IP address, browser and device, and security logs.

### If you attend our training or CPD
- your name, school, role, booking and attendance details, and any feedback you give us.

### If you receive our emails
- your contact details and marketing preferences, and records of the emails we send you [confirm whether our email system records opens and clicks].
''')),

('children', "Children's information", md('''
The standard imoves platform is designed for teachers to use with their classes. Pupils do not have accounts or sign in, and schools do not need to give us pupils' names or any other identifiable pupil information. We do not ask for pupils' health, medical, attainment or behaviour records. Schools should not add pupil information to the platform.

We may occasionally receive information about a child in other ways, for example:

- when a teacher or parent mentions a child in an email or a support request;
- when a school shares photos, videos, work or comments with us for a case study, testimonial or social media post;
- when we deliver separately agreed activities, such as workshops, events or research projects.

We use that information only for the purpose it was shared for, share it no more widely than necessary and keep it no longer than we need it. We publish a child's image, name or work only where the school has confirmed it has the necessary permission [confirm how this is checked and recorded]. If a separately agreed activity needs pupil information, we agree specific data protection arrangements with the school before it starts.
''')),

('sources', 'Where we get information from', md('''
We get personal information:

- from you, when you contact us, sign up, buy, renew, book training or use the platform;
- from your school, trust or employer, when it sets up or manages your account or places an order;
- from publicly available education-sector sources, such as school websites, where this is lawful and appropriate;
- automatically, when you use our website and platform.
''')),

('lawful-bases', 'Why we use information and our lawful bases', md('''
Where we are the controller, we rely on the following lawful bases.

| Purpose | Lawful basis |
| Answering enquiries, arranging demos and preparing quotes | Legitimate interests (responding to schools and teachers), or steps you ask us to take before a contract |
| Providing an individual teacher subscription | Contract |
| Setting up and supporting a school's or trust's subscription, and dealing with its named contacts | Legitimate interests (delivering the contract we have with the school or trust) |
| Invoicing, accounts and tax records | Contract and legal obligation |
| Service messages, such as renewal reminders, account and security notices | Contract, or legitimate interests |
| Marketing emails to school and other work email addresses | Legitimate interests, following the email marketing rules (see section 7) |
| Marketing emails to personal email addresses | Consent, or the "soft opt-in" for existing customers [confirm which we use] |
| Analytics and advertising cookies | Consent |
| Keeping our website and platform secure and preventing misuse | Legitimate interests |
| Improving our resources and services | Legitimate interests |
| Recovering unpaid fees and dealing with legal claims | Legitimate interests, and legal obligation where it applies |

Where we rely on legitimate interests, we have balanced our interests against yours. You can object at any time (see section 14).
''')),

('marketing', 'Marketing emails', md('''
We send news, offers and free resources to school and other work email addresses where the law allows, and to personal email addresses only with consent or where you are an existing customer and did not opt out [confirm]. Every marketing email includes an unsubscribe link.

You can stop marketing emails at any time by using that link or by emailing {info@imoves.com>>mailto:info@imoves.com}. We keep a short record that you have unsubscribed, so that we do not email you again by mistake. We will still send service messages needed to run your account or subscription, such as renewal reminders.
''')),

('sharing', 'Who we share information with', md('''
We share personal information only where we need to:

- **Service providers** who run systems for us, such as hosting, our database, email, customer records and payments (see section 9). They act on our instructions under written data protection terms.
- **Your school or trust.** If your account is part of a school or trust subscription, its account administrators can see your account details and how you use the platform.
- **Professional advisers**, such as accountants, lawyers and insurers.
- **Regulators, courts and public authorities**, where the law requires it.
- **A buyer or successor**, if all or part of our business is sold or reorganised, under confidentiality terms.

[Confirm whether any information is shared with partners, for example Davies Sports for member benefits. If not, delete this line.]

We do not sell personal information.
''')),

('suppliers', 'Our main suppliers', md('''
These are the main suppliers that process personal information for us. [Confirm each row before publication.]

| Supplier | What they do for us | Where the data is |
| Cloudflare, Inc. | Delivers and protects our website, hosts our videos (Cloudflare Stream) [and hosts the new platform: confirm which Cloudflare services the platform uses] | Cloudflare's worldwide network, including the UK, Europe and the United States |
| Supabase | Database for the new imoves platform [confirm the other Supabase services used: sign-in, file storage, backups] | Main database and backups: [Supabase region to confirm]. Service logs: Europe. Support: worldwide, on request |
| Quickbase, Inc. | Database for our current platform, until the move to the new platform is complete | United States |
| [Customer records, booking and email marketing provider to confirm, for example HighLevel (LeadConnector)] | Customer and enquiry records, demo bookings, marketing emails | [to confirm] |
| [Payment provider to confirm] | Card payments for subscriptions | [to confirm] |
| [Email and office software to confirm] | Our email and documents | [to confirm] |
| [Accounting software to confirm] | Invoices and accounts | [to confirm] |
| Analytics and advertising providers (see section 11) | Website statistics and advertising, only with your consent | [to confirm once the cookie decision is made] |

### Cloudflare
Cloudflare provides the network that delivers imoves.com. When you visit, your browser connects to Cloudflare, which sends you our pages, protects the site from attacks and misuse, and keeps short-lived technical logs such as IP addresses and the pages requested. Our website videos are stored and played through Cloudflare Stream. [Confirm the Cloudflare services used by the new platform, for example hosting the application and protecting platform.imoves.com.]

Cloudflare acts as our processor under its Data Processing Addendum. Because Cloudflare runs a worldwide network, information can be handled in data centres outside the UK, including in the United States (see section 10).

### Supabase
Supabase provides the database behind the new imoves platform, where teacher accounts and platform usage are stored. [Confirm which Supabase services we use: database, sign-in (authentication), file storage, backups.]

Our main database and its backups are hosted in [Supabase region to confirm, for example London], on Amazon Web Services. Some processing happens elsewhere: Supabase handles its service logs and usage information outside our region (it says in European data centres), and its support team, which works worldwide, can see our data only when we ask for help or to deal with a security incident. Supabase is based in Singapore and the United States, so transfers to it are covered by the safeguards in section 10.

### Quickbase and our move to the new platform
We are moving the imoves platform from Quickbase to our new system built on Cloudflare and Supabase. Until the move is complete, the current platform and its data stay on Quickbase, Inc., which hosts it in the United States. Quickbase acts under its Data Protection Addendum and takes part in the UK Extension to the EU-US Data Privacy Framework.

For a short period, both platforms may hold the same account information. When the move is finished and checked, we will ask Quickbase to delete imoves data, and we will update this section. [Expected date for Quickbase to stop processing imoves data, and how deletion will be confirmed: to confirm.]

### Our sub-processors for schools
Where we act as a processor for a school or trust, the suppliers that can access school staff account information are our sub-processors. We keep a current list [where the list will be published: to confirm] and tell school customers about changes as our Data Processing Addendum requires.
''')),

('transfers', 'International transfers', md('''
Some of our suppliers handle personal information outside the UK. When they do, we make sure one of the safeguards allowed by UK data protection law is in place, such as:

- UK "adequacy" regulations, including the UK Extension to the EU-US Data Privacy Framework for certified US companies;
- the EU Standard Contractual Clauses with the UK Addendum, or the UK International Data Transfer Agreement.

Cloudflare relies on the Data Privacy Framework and, where that does not apply, the Standard Contractual Clauses with the UK Addendum. Supabase relies on the Standard Contractual Clauses with the UK Addendum. Quickbase relies on the Data Privacy Framework. You can ask us for more detail about these safeguards.
''')),

('cookies', 'Cookies and similar technologies', md('''
Cookies are small files that a website stores on your device. Similar technologies include pixels, tags and local storage. The law allows us to use some of them without asking, because the website cannot work without them. For all others, we ask for your consent first, and you can change your mind at any time.

[Decision for Ian: which analytics and advertising tools the new website will use. This section must list exactly those, and the site must ask for consent before any of them runs.]

| Technology | Provided by | What it does | Consent needed? |
| Platform sign-in cookie [name to confirm] | imoves | Keeps you signed in to the platform | No: strictly necessary |
| Security cookie, such as __cf_bm [confirm whether used] | Cloudflare | Tells people apart from automated traffic | No: strictly necessary |
| Cookie choice record [once a consent tool is in place] | imoves | Remembers your cookie choices | No: strictly necessary |
| Google Analytics [keep or remove: to decide] | Google | Shows which pages are used, so we can improve the site | Yes |
| Hotjar [keep or remove: to decide] | Hotjar | Records how people move around pages | Yes |
| Google Ads, Meta Pixel and X Pixel [keep or remove: to decide] | Google, Meta, X | Measures and targets our advertising | Yes |
| Nudgify [keep or remove: to decide] | Nudgify | Shows notifications about recent activity on the site | Yes |

Videos on our website play through Cloudflare Stream [confirm whether the player stores anything on your device]. Links to our demo booking page and the imoves platform take you to services with their own cookie information.

You can change your choices through [Cookie settings link: once the consent tool is in place], and you can also delete or block cookies in your browser settings. Blocking strictly necessary cookies may stop parts of the website or platform working.
''')),

('security', 'How we keep information secure', md('''
We use technical and organisational measures that are appropriate to the information we hold and the risks to it. We review them as our systems change. They include:

- encrypted connections (HTTPS) to our website and platform;
- access to our administrative systems and customer data limited to authorised imoves staff, who use stronger sign-in protection, including multi-factor authentication [confirm this is in place on every administrative system];
- password-protected teacher accounts, with passwords stored only in protected (hashed) form [confirm for the new platform];
- separate permissions for school administrators, who can manage other staff accounts [confirm whether school administrators are offered or required to use multi-factor authentication];
- suppliers chosen for their security standards, bound by written data protection terms.

To protect our systems, we do not publish more detail than this. Schools can ask us for further information about our security arrangements.

You can help by using a strong password that you do not use anywhere else, keeping your sign-in details to yourself, and telling us straight away if you think someone else has used your account. School administrators should remove staff who leave.

If a personal data breach happens, we will deal with it promptly and tell the ICO, affected schools and affected people where the law requires.
''')),

('retention', 'How long we keep information', md('''
We keep personal information only for as long as we need it for the purpose we collected it for, including meeting legal, accounting and regulatory requirements. [Retention periods to confirm. Each row needs a period that imoves can actually deliver.]

| Information | How long we keep it |
| Enquiries from people who do not become customers | [period to confirm] |
| Customer, contract, invoice and payment records | [period to confirm: company and tax law normally require financial records to be kept for at least six years] |
| Teacher accounts in an active subscription | For as long as the subscription is active |
| Teacher accounts after a subscription ends or is cancelled | [period to confirm before deletion or anonymisation] |
| Support emails and correspondence | [period to confirm] |
| Technical, security and usage logs | [period to confirm, including our suppliers' log settings] |
| Database backups | Overwritten on a rolling cycle, so deleted information can stay in a backup until it is overwritten [backup cycle to confirm] |
| Marketing records | Until you unsubscribe. We then keep a short record so that we do not email you again |
| Data on our current platform (Quickbase) | Until the move to the new platform is complete and checked, then deleted [date to confirm] |

Where we act as a processor, we delete or return school data at the end of the service, as our Data Processing Addendum sets out.
''')),

('your-rights', 'Your rights', md('''
Where we are the controller, you have the right to:

- ask for a copy of your personal information;
- ask us to correct information that is wrong or incomplete;
- ask us to delete your information;
- ask us to limit how we use your information;
- object to our use of your information where we rely on legitimate interests, and to marketing at any time;
- ask for information you gave us in a portable format, in some circumstances;
- withdraw your consent at any time, where we rely on consent.

Some rights apply only in certain circumstances. We normally reply within one month and do not charge a fee. We may need to confirm your identity first.

Where we hold your information for your school or trust as its processor, please send your request to your school or trust. If you send it to us, we will pass it on and help them respond.
''')),

('complaints', 'Complaints', md('''
If you are unhappy with how we have used your personal information, please tell us first, at {ian@imoves.com>>mailto:ian@imoves.com} or by post. We will acknowledge your complaint within 30 days and tell you the outcome [confirm the internal complaints process].

You also have the right to complain to the Information Commissioner's Office, the UK's data protection regulator: {ico.org.uk/make-a-complaint>>https://ico.org.uk/make-a-complaint/}.
''')),

('links', 'Links to other websites', md('''
Our website links to other websites, such as social media and our partners. We are not responsible for how they use personal information, so please read their privacy information when you visit them.
''')),

('changes', 'Changes to this policy', md('''
We update this policy when our services, suppliers or the law change. The latest version is always on this page, with the date it was revised. Where we change the suppliers that handle school staff account information, we also tell school customers as our Data Processing Addendum requires.
''')),

('contact', 'Contact us', md('''
For any question or request about your personal information, contact Ian Pickles, imoves active education ltd, 109 Rustlings Road, Sheffield, S11 7AB, or email {ian@imoves.com>>mailto:ian@imoves.com}.
''')),
]

# =====================================================================================================
# TERMS AND CONDITIONS (commercial baseline: the September 2026 version, unchanged unless marked)
# =====================================================================================================
T_INTRO = md('''
These terms govern your use of our website (imoves.com), our learning platform (platform.imoves.com) and the resources and services that come with them.
''').replace('<p>', '<p class="legal-intro">', 1)

TERMS = [
('introduction', 'Introduction', md('''
By buying or using an imoves subscription, licence, website or resource, you agree to these terms.

If you buy on behalf of a school, academy trust, organisation or other establishment, you confirm that you have authority to enter into the agreement on its behalf.

[Proposed change for approval: add the next paragraph, so individual teachers know that consumer law applies to them.] If you buy an individual teacher subscription for yourself, rather than for a school or organisation, you are a consumer. Some parts of these terms apply differently to you, as explained below, and nothing in them affects your legal rights as a consumer.
''')),

('licence', 'Licence to use imoves', md('''
Unless otherwise stated, imoves active education ltd owns, or is licensed to use, the intellectual property rights in the website, platform and materials made available through them. All such rights are reserved.

Each school licence covers one educational establishment or site unless a multi-school or trust licence has been agreed in writing. An individual teacher licence may only be used by the teacher for whom it was purchased.

Subject to the licence purchased, authorised users may view, stream and download materials for teaching purposes and may print resources for use within the licensed school or organisation.

You must not, except where expressly permitted by us in writing:

- republish imoves materials on another website or public platform;
- sell, rent, sub-license or commercially exploit imoves materials;
- reproduce or distribute materials outside the licensed school or organisation;
- share individual teacher account credentials with another person; or
- remove copyright, trade mark or other proprietary notices from imoves materials.

You are responsible for obtaining and maintaining the equipment, software, internet connection and other services required to access imoves.
''')),

('teaching', 'Teaching use and responsibility', md('''
imoves resources are teaching resources. The school, organisation and individual teacher remain responsible for deciding whether an activity is appropriate for the children taking part, taking account of age, ability, additional needs, space, equipment and any relevant medical or safety information.

Users should hold any qualifications, training or professional status required by their employer or applicable education standards for the activities they deliver.
''')),

('payment', 'Subscriptions, invoices and payment', md('''
The subscription period, products purchased and applicable fees will be shown on the invoice, order confirmation or other written agreement between you and imoves.

For a new school subscription paid by invoice, payment is due within 14 days of the invoice date unless different payment terms have been agreed in writing.

For an annual school subscription that renews automatically, imoves will normally issue the renewal invoice approximately one month before the end of the current subscription period. Payment for the renewed subscription is due within 14 days of the renewal date shown on the invoice.

For subscriptions paid by card through a third-party payment provider, the subscription will renew at the interval selected when purchased (for example monthly or annually) unless cancelled in accordance with the instructions provided at purchase.

If fees are not paid when due, imoves may suspend access to the relevant subscription until payment has been received.
''')),

('renewal', 'Automatic renewal and cancellation', md('''
Annual school subscriptions paid by invoice renew automatically at the end of the current subscription period unless the school tells imoves in writing before the renewal date that it does not wish to renew.

imoves will normally send a renewal invoice approximately one month before the renewal date. This is a reminder of the upcoming renewal and does not change the requirement to notify imoves before the renewal date if the school does not wish to continue.

To cancel an annual school renewal, email {annette@imoves.com>>mailto:annette@imoves.com} before the renewal date. If no cancellation is received before the renewal date, the subscription will renew for the next subscription period and the renewal fee will become payable.

If a customer believes a renewal notice or invoice has been sent to an out-of-date contact address, the customer should tell imoves as soon as possible. Schools and organisations are responsible for keeping their main contact and billing details up to date.

For card subscriptions, cancellation will take effect in accordance with the cancellation process and billing cycle shown by the relevant payment provider.
''')),

('cancellation', 'Initial cancellation period', md('''
For a new subscription purchased directly from imoves by invoice, imoves offers a 14-day cancellation period from the invoice date unless a different arrangement has been agreed in writing. A customer wishing to use this cancellation period should contact {annette@imoves.com>>mailto:annette@imoves.com} within those 14 days.

This is a contractual cancellation right offered by imoves and does not affect any statutory rights that may apply.

[Proposed change for approval: add the next two paragraphs, which set out the cancellation right that consumers already have by law. Wording to be checked with the card checkout before publication.] **Individual teachers buying as consumers.** If you buy an individual teacher subscription online for yourself, you have a legal right to cancel within 14 days of the day you buy it, without giving a reason. To cancel, email {annette@imoves.com>>mailto:annette@imoves.com} or follow the instructions given at purchase. We will refund you within 14 days, using the payment method you used.

If you ask for access to start straight away and confirm that you understand you will lose the right to cancel once access begins, you will not be able to cancel under this paragraph after you start using the subscription. This does not affect your right to cancel future renewals.
''')),

('late-payment', 'Late payment', md('''
If a school, organisation or individual fails to pay fees when due, imoves may exercise any rights available to it under the Late Payment of Commercial Debts (Interest) Act 1998 and other applicable law, including charging statutory interest and any applicable statutory compensation.

Where an invoice remains unpaid more than 30 days after the applicable due date, imoves also reserves the right, where legally permitted and reasonable in the circumstances, to charge an administration fee of up to £100 to reflect additional work and costs associated with recovering the overdue payment.

[Proposed change for approval: the 1998 Act applies only to business customers, such as schools, trusts and organisations, and not to individual teachers buying as consumers. Proposed wording: replace "a school, organisation or individual" with "a school, academy trust or other organisation", and add this sentence:] These late payment charges do not apply to individual teachers buying as consumers.

imoves may suspend access to the subscription while amounts remain overdue. Suspension does not remove the customer's obligation to pay sums that have already become due.
''')),

('acceptable-use', 'Acceptable use', md('''
You may use imoves to support teaching, physical activity, PE, dance, active learning and related activities within the scope of the licence purchased.

You must not use the website, platform or resources:

- in any unlawful, fraudulent, harmful or misleading way;
- to introduce viruses, malware or other malicious software;
- to attempt unauthorised access to our systems or another user's account;
- to conduct systematic or automated scraping, data mining, data extraction or similar activity without our written consent; or
- in a way that materially damages or impairs the availability, security or operation of the service.
''')),

('accounts', 'Accounts, access and security', md('''
Access to parts of the platform is restricted to authorised users. Where a user ID, password or other login credential is issued, you must keep it confidential and must not allow unauthorised people to use it.

You must tell us promptly if you believe your account has been used by someone else or your sign-in details have been disclosed.

Schools and organisations are responsible for deciding which staff have access, for giving administrator rights only to staff who need them, and for removing access promptly when staff leave or no longer need it.

We may ask some users, such as school administrators, to use additional sign-in checks, such as multi-factor authentication, to protect accounts. [Confirm whether the new platform offers or requires this before publication; delete this paragraph if not.]

imoves may suspend or disable an account where reasonably necessary for security, misuse, breach of these terms or non-payment.
''')),

('data-protection', 'Data protection and privacy', md('''
Each party will comply with applicable UK data protection law, including the UK GDPR and the Data Protection Act 2018.

Where a school, academy trust or other subscribing organisation provides staff account details to imoves so that imoves can provide, administer, secure or support the platform, the subscribing organisation is normally the Data Controller and imoves acts as its Data Processor.

Where imoves acts as a Processor, the processing is governed by the imoves UK GDPR Data Processing Addendum [where the Data Processing Addendum is published or how to request it: to confirm], which forms part of the agreement between the parties where applicable. It sets out how we use sub-processors, such as our hosting and database providers, and how we tell customers about changes to them.

The standard platform does not require schools to provide identifiable pupil information, and schools should not add it unless a feature specifically requires it and suitable data protection arrangements have been agreed in writing.

imoves may also act as an independent Data Controller for its own business purposes, including billing, contract administration, legal compliance, customer communications and other processing described in the {imoves Privacy Policy>>/privacy-policy/}.

The current imoves Privacy Policy and Data Processing Addendum should be read alongside these terms.
''')),

('availability', 'Availability, updates and changes to the service', md('''
imoves aims to keep the platform and resources available but does not guarantee uninterrupted or error-free access. Temporary interruptions may occur for maintenance, updates, security work, problems with the third-party hosting and infrastructure services we rely on, or circumstances outside our reasonable control.

We may update, replace, reorganise or withdraw individual resources and features from time to time, and we may change the systems and suppliers used to provide the service. Where a material change substantially affects a paid subscription, we will act reasonably and, where appropriate, provide notice.
''')),

('ip', 'Intellectual property and user materials', md('''
All intellectual property rights in imoves content remain with imoves or the relevant rights holder.

If a user sends imoves feedback, suggestions, comments or materials for customer support purposes, the user grants imoves the rights reasonably necessary to use that material for the purpose for which it was provided. Nothing in these terms gives imoves ownership of a school's own materials or personal data.
''')),

('liability', 'Limitation of liability', md('''
Nothing in these terms excludes or limits liability where it would be unlawful to do so, including liability for death or personal injury caused by negligence, fraud or fraudulent misrepresentation.

Subject to the paragraph above, imoves will not be liable for indirect or consequential loss, loss of profit, loss of revenue, loss of anticipated savings or loss of business opportunity arising from use of the service.

Any limitation or exclusion of liability relating to personal data is subject to the parties' obligations under applicable data protection law and the imoves Data Processing Addendum.
''')),

('breach', 'Breach and suspension', md('''
If you breach these terms, imoves may take reasonable action including warning you, suspending access, disabling accounts or terminating the licence where the breach is serious or is not remedied within a reasonable period after notice.
''')),

('changes', 'Changes to these terms', md('''
We may revise these terms from time to time. Revised terms will apply from the date they are published on the imoves website, except that a material change affecting an existing paid subscription will not retrospectively remove rights already acquired under that subscription.
''')),

('assignment', 'Assignment and subcontracting', md('''
imoves may assign or subcontract its rights and obligations where reasonably necessary to operate the business or provide the service, including by using third-party hosting, database and other infrastructure providers. Any subcontracting involving personal data will remain subject to the applicable data protection obligations and the imoves Data Processing Addendum.

A customer may not transfer its subscription or rights under these terms to another organisation without imoves' written consent, except where the school or organisation changes name or legal structure and imoves agrees that the licence should continue.
''')),

('severability', 'Severability', md('''
If any provision of these terms is found to be unlawful, invalid or unenforceable, that provision will be treated as modified to the minimum extent necessary or, if necessary, deleted. The remaining provisions will continue in effect.
''')),

('third-parties', 'Third-party rights', md('''
These terms are for the benefit of the customer and imoves and are not intended to give any third party a right to enforce them, except where the law expressly provides otherwise.
''')),

('entire-agreement', 'Entire agreement', md('''
These terms, together with the applicable invoice or order confirmation, Privacy Policy and, where applicable, Data Processing Addendum, form the agreement relating to the relevant subscription and supersede previous discussions or representations about that subscription, except for any separate written agreement expressly stated to take precedence.
''')),

('law', 'Law and jurisdiction', md('''
These terms are governed by the law of England and Wales. The courts of England and Wales will have jurisdiction over disputes arising from or connected with these terms.

[Proposed change for approval: add] If you are a consumer living in Scotland or Northern Ireland, you may also bring proceedings in your local courts.
''')),

('accreditation', 'Professional status and accreditation', md('''
imoves may refer on its website and marketing materials to current professional approvals, accreditations or memberships. Such statements apply only for as long as the relevant approval, accreditation or membership remains current.

At the date of these terms, imoves' PE curriculum resource is approved by the Association for Physical Education (afPE). [Confirm the afPE approval is current on the revision date.]
''')),

('company', 'Company details', md('''
The full company name is imoves active education ltd, trading as imoves. The business is owned by Imogen Pickles and Ian Pickles.

imoves active education ltd is registered in England and Wales under company number 07234665. Its registered office is 109 Rustlings Road, Sheffield, S11 7AB. VAT number 990 2257 12.

General enquiries: {info@imoves.com>>mailto:info@imoves.com}. Accounts and cancellations: {annette@imoves.com>>mailto:annette@imoves.com}.
''')),
]

def build(slug, title, desc, intro, sections, summary=''):
    meta = (f'<span>{S.ph(REVISED)}</span>'
            '<span>Replaces the version revised September 2026</span>')
    body = S.legal_doc(title, meta, sections, intro=intro, summary=summary, draft=DRAFT)
    out = os.path.join(HERE, 'site', slug, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(S.page(f'{title} | imoves', desc, body, canonical=f'https://imoves.com/{slug}'))
    print('wrote', os.path.relpath(out, HERE))

build('privacy-policy', 'Privacy Policy',
      'How imoves active education ltd uses personal information: our role for schools, the suppliers we use, cookies, security and your rights.',
      P_INTRO, PRIVACY, P_SUMMARY)
build('terms-and-conditions', 'Terms and Conditions',
      'The terms for imoves subscriptions and licences for schools, academy trusts and teachers: payment, renewal, cancellation, acceptable use and data protection.',
      T_INTRO, TERMS)
