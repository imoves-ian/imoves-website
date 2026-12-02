#!/usr/bin/env python3
"""Build the two legal pages in the Playground: /privacy-policy/ and /terms-and-conditions/.

    python3 playground/make-legal.py

New documents (Ian's revised brief, 2 Dec 2026), written for imoves operating on Cloudflare and
Supabase. The September 2026 versions were used as reference for the business model and commercial
terms, not as a template. The Terms include the UK GDPR Article 28 processor terms as Schedule 1, so
there is no separate customer-facing Data Processing Addendum.

The pages are clean drafts. Decisions and confirmations still needed before launch are in the Claude
Project doc "Legal pages - launch decisions and actions (2 Dec 2026)", not in the page text. The
"Draft for approval" notice counts as an open item in check.py, so neither page can reach staging
until it is removed (set DRAFT = '' once Ian approves).

Same addresses as today; both pages stay noindex, as on the live site. The live meta descriptions
name the old company (imovesdance uk ltd), so new ones are drafted for the SEO Manager.
"""
import os
import shared as S
from legal_markup import md

HERE = os.path.dirname(os.path.abspath(__file__))
UPDATED = 'Last updated December 2026'
DRAFT = '<p><strong>Draft for approval.</strong> Not yet in force.</p>'
EMAIL = '{ian@imoves.com>>mailto:ian@imoves.com}'
INFO = '{info@imoves.com>>mailto:info@imoves.com}'
ACCOUNTS = '{annette@imoves.com>>mailto:annette@imoves.com}'

def lead(text):
    return md(text).replace('<p>', '<p class="legal-intro">', 1)

# =====================================================================================================
# PRIVACY POLICY
# =====================================================================================================
P_INTRO = lead('''
This policy explains how imoves active education ltd ("imoves", "we", "us") collects and uses personal information when you visit our website, contact us, buy or manage a subscription, attend our training or use the imoves platform.
''')

P_SUMMARY = '<div class="legal-summary"><h2>In brief</h2>' + md(f'''
- The imoves platform is a teaching resource for teachers and school staff. Pupils do not have accounts, and schools do not need to give us any pupil information.
- When a school or trust sets up staff accounts, the school or trust is responsible for that information and we process it on its behalf. For our own sales, billing and marketing, we are responsible.
- Our website and platform run on Cloudflare and Supabase, two established infrastructure providers.
- We do not sell personal information.
- Questions about your information: {EMAIL}.
''') + '</div>'

PRIVACY = [
('who-we-are', 'Who we are', md(f'''
imoves active education ltd trades as imoves. We provide digital teaching resources, training and support for primary schools, academy trusts and teachers.

We are registered in England and Wales under company number 07234665. Our registered office is 109 Rustlings Road, Sheffield, S11 7AB.

For anything about your personal information, contact Ian Pickles at {EMAIL} or write to us at our registered office.
''')),

('our-role', 'Our role', md('''
Data protection law distinguishes between a **controller**, which decides why and how personal information is used, and a **processor**, which uses it on a controller's behalf. imoves is one or the other depending on the activity.

| Activity | Our role |
| Our website, enquiries, demos and free trials | Controller |
| Free membership accounts, including accounts that move to free membership when a subscription or free trial ends | Controller |
| Quotes, orders, invoices, renewals and contracts | Controller |
| Individual teacher subscriptions | Controller |
| Customer records, service messages and marketing | Controller |
| Training and CPD bookings | Controller |
| Security of our systems and preventing misuse | Controller |
| Staff accounts provided or managed by a school or trust under its subscription, including the usage information we report to it | Processor, for the school or trust |

The same person can fall under both. For example, a teacher's account on a school subscription is held for the school, while the same teacher's name on an invoice is part of our own records.

Where we are a processor, we act only on the school's or trust's instructions, under the data processing terms in Schedule 1 of our {Terms and Conditions>>/terms-and-conditions/#schedule-1}. The school or trust is responsible for telling its staff how it uses their information, so please ask your school if you have a question about your school account.
''')),

('information', 'Information we collect', md('''
### Website visitors
- IP address, browser and device information, and the pages you visit;
- technical and security logs created when our website is delivered to you;
- with your consent, information collected by analytics and advertising cookies (see section 12).

### Enquiries and customers
- name, school, trust or organisation, and job title;
- work email address, telephone number and other contact details;
- your enquiries and our replies, including notes of calls and meetings;
- orders, invoices, purchase orders, payments and renewals.

Card payments are handled by our payment provider. We do not receive or store full card details.

### Platform users
- name, school or trust, role and work email address;
- user ID, account status and permissions, such as school administrator rights;
- sign-in details, which are protected so that we cannot read your password;
- when you sign in, and which lessons and resources you view and use;
- technical information such as IP address, browser and device, and security logs.

### Training and CPD
- name, school, role, booking and attendance details, and any feedback you give us.

### Marketing
- contact details, marketing preferences and a record of the emails we send you.
''')),

('children', "Information about children", md('''
The imoves platform is designed for teachers to use with their classes. It is not a pupil management system or a learning platform for children. Pupils do not have accounts and do not sign in. Schools do not need to give us pupils' names, attainment, health information or any other pupil records, and should not add pupil information to the platform.

We may occasionally receive information about a child in other ways, for example when a teacher or parent mentions a child in an email, when a school shares photos, videos or work with us for a case study or testimonial, or when we deliver an activity separately agreed with a school. We use that information only for the purpose it was shared for, and we publish a child's image, name or work only where the school has confirmed it has the necessary permission. Where an agreed activity needs pupil information, we agree the data protection arrangements with the school before it starts.
''')),

('use', 'How we use information and our lawful bases', md('''
Where we are the controller, we use personal information for these purposes.

| Purpose | Lawful basis |
| Answering enquiries, arranging demos and free trials, and preparing quotes | Legitimate interests in responding to schools and teachers, or steps you ask us to take before a contract |
| Providing an individual teacher subscription | Contract |
| Setting up and supporting a school's or trust's subscription and dealing with its contacts | Legitimate interests in delivering our contract with the school or trust |
| Invoicing, accounts and tax records | Contract and legal obligation |
| Service messages, such as renewal reminders and account notices | Contract or legitimate interests |
| Marketing emails to work email addresses | Legitimate interests (see section 6) |
| Marketing emails to personal email addresses | Consent, or our existing relationship with you as a customer |
| Analytics and advertising cookies | Consent |
| Keeping our website and platform secure and preventing misuse | Legitimate interests |
| Improving our resources and services | Legitimate interests |
| Recovering unpaid fees and dealing with legal claims | Legitimate interests and legal obligation |

Where we rely on legitimate interests, we have weighed our interests against yours, and you can object (see section 13). Where we rely on consent, you can withdraw it at any time.
''')),

('marketing', 'Marketing communications', md(f'''
We send news, offers and free teaching resources by email. We send them to school and work email addresses where the law allows, and to personal email addresses only with your consent or where you are a customer and have not opted out.

Every marketing email includes an unsubscribe link, and you can also unsubscribe by emailing {INFO}. We keep a short record of your request so that we do not contact you again by mistake. We will still send messages you need about your account or subscription.
''')),

('sharing', 'Who we share information with', md('''
We share personal information only where necessary:

- **Service providers** that run systems for us (see section 8). They act on our instructions under written data protection terms.
- **Your school or trust.** If your account is part of a school or trust subscription, its account administrators can see your account details and how you use the platform.
- **Professional advisers**, such as accountants, lawyers and insurers.
- **Regulators, courts and public authorities**, where the law requires.
- **A buyer or successor** of all or part of our business, under confidentiality terms.

We do not sell personal information.
''')),

('providers', 'Our infrastructure and service providers', md('''
### Cloudflare
Cloudflare, Inc. provides the network, hosting and security services that deliver our website and platform. When you visit, your browser connects to Cloudflare, which delivers our pages and videos, protects our services from attacks and misuse, and keeps short-lived technical logs such as IP addresses and the pages requested. Cloudflare operates data centres around the world.

### Supabase
Supabase provides the database and related services that run the imoves platform, including where teacher accounts and platform usage are stored. The main platform database is hosted in the region we select. Supabase's support and some of its service operations take place in other countries, including Singapore and the United States, where the safeguards in section 9 apply.

### Other providers
We also use providers for:

- customer records, enquiry forms and demo bookings;
- sending emails, including marketing emails;
- card payments;
- email, documents and accounting;
- website analytics and advertising, only with your consent (see section 12).

Each acts under written terms that require it to protect personal information and use it only to provide its service to us.

### Sub-processors for schools and trusts
Where we process staff account information for a school or trust, these providers act as our sub-processors:

| Sub-processor | Service |
| Cloudflare, Inc. | Hosting, content delivery and security for the imoves platform |
| Supabase | Database and related services for the imoves platform |

We will update this list, and tell school and trust customers in advance, before adding or replacing a sub-processor, as set out in Schedule 1 of our Terms and Conditions.
''')),

('transfers', 'International transfers', md('''
Some of our providers process personal information outside the UK, including in the European Union, the United States and Singapore. When they do, we rely on a safeguard recognised by UK data protection law, such as:

- UK adequacy regulations, including the UK Extension to the EU-US Data Privacy Framework for certified US companies; or
- the EU Standard Contractual Clauses with the UK Addendum, or the UK International Data Transfer Agreement.

Cloudflare relies on the Data Privacy Framework and, where that does not apply, the Standard Contractual Clauses with the UK Addendum. Supabase relies on the Standard Contractual Clauses with the UK Addendum. You can ask us for more information about these safeguards, and schools can ask us where their data is stored.
''')),

('retention', 'How long we keep information', md('''
We keep personal information only for as long as we need it. How long depends on the type of information and why we hold it.

| Information | How long we keep it |
| Enquiries from people who do not become customers | While the conversation is active and for a reasonable period afterwards, then deleted |
| Customer, contract, invoice and payment records | For the customer relationship and afterwards for as long as tax and company law require |
| Staff accounts on a school or trust subscription | For the subscription. When it ends, accounts move to free membership unless the school or trust asks us to delete them (see Schedule 1 of our Terms and Conditions) |
| Individual teacher and free membership accounts | While you have an account. When a subscription or free trial ends, your account moves to free membership. You can ask us to close it and delete your information at any time |
| Support correspondence | For as long as we need it to resolve your request and refer back to it |
| Technical and security logs | For short periods set by our systems, unless needed to investigate a security problem |
| Database backups | Overwritten on a rolling cycle, so deleted information may remain in backups for a limited time |
| Marketing records | Until you unsubscribe, after which we keep a short suppression record |

We may keep information for longer where the law requires it or where we need it to deal with a legal claim.
''')),

('security', 'Security', md('''
We protect personal information with technical and organisational measures that are appropriate to the information we hold and the risks to it. The platform holds information about teachers and school staff, not pupil records, and our measures reflect that, while treating all personal information with care.

Our approach includes:

- encrypted connections to our website and platform;
- access to customer information limited to imoves staff who need it, with stronger protection for administrative access;
- separate permissions for school administrators, who manage their own staff's access;
- established infrastructure providers with recognised security standards, bound by written data protection terms;
- reviewing our measures as our services develop.

We do not publish detailed security information, as this could help someone attack our systems. Schools can contact us for more information.

You can help by keeping your password private and not using it elsewhere, and by telling us straight away if you think your account has been misused. School administrators should remove access for staff who leave.

If a personal data breach occurs, we will act promptly and notify the ICO, affected schools and affected people where the law requires.
''')),

('cookies', 'Cookies and similar technologies', md('''
Cookies are small files that a website stores on your device. Similar technologies include pixels, tags and local storage. We use them in three ways:

- **Strictly necessary.** These make our website and platform work and keep them secure. The law allows them without consent.
- **Analytics.** These help us understand how our website is used, so we can improve it. We use them only with your consent.
- **Advertising.** These help us measure our advertising and show relevant adverts on other websites. We use them only with your consent.

| Technology | Provider | Purpose | Category |
| Sign-in cookies | imoves | Keep you signed in to the platform | Strictly necessary |
| Security cookies | Cloudflare | Protect our services from automated attacks | Strictly necessary |
| Cookie preference record | imoves | Remember your cookie choices | Strictly necessary |
| Google Analytics | Google | Website statistics | Analytics |
| Google Ads | Google | Measure our adverts and show adverts to previous visitors | Advertising |
| Meta Pixel | Meta | Measure our adverts and show adverts to previous visitors | Advertising |

When you first visit our website, we ask whether you accept analytics and advertising cookies. Nothing in those categories runs unless you accept. You can change your choice at any time through the Cookie settings link at the bottom of every page, and you can also block or delete cookies in your browser. Blocking strictly necessary cookies may stop parts of the website or platform working.

Links to other services, such as our demo booking page, take you to websites with their own cookie information.
''')),

('rights', 'Your rights', md('''
Where we are the controller, you have the right to:

- ask for a copy of your personal information;
- ask us to correct information that is wrong or incomplete;
- ask us to delete your information;
- ask us to restrict how we use it;
- object to our use of it where we rely on legitimate interests, and to marketing at any time;
- receive information you gave us in a portable format, in some circumstances;
- withdraw consent at any time, where we rely on consent.

Some rights apply only in certain circumstances. We will normally respond within one month and do not charge a fee. We may need to confirm your identity first.

If we hold your information for your school or trust, please contact them. If you contact us, we will pass your request to them and help them respond.
''')),

('contact', 'Contact and complaints', md(f'''
To ask a question, make a request or complain about how we use your personal information, contact Ian Pickles at {EMAIL} or imoves active education ltd, 109 Rustlings Road, Sheffield, S11 7AB. We will acknowledge a complaint within 30 days and let you know the outcome.

You can also complain to the Information Commissioner's Office, the UK data protection regulator, at {{ico.org.uk/make-a-complaint>>https://ico.org.uk/make-a-complaint/}}.
''')),

('changes', 'Changes to this policy', md('''
We update this policy when our services, providers or the law change. The current version is always on this page, with the date it was last updated.
''')),
]

# =====================================================================================================
# TERMS AND CONDITIONS
# =====================================================================================================
T_INTRO = lead('''
These terms apply when a school, academy trust, other organisation or individual teacher subscribes to imoves or uses our website, platform and resources. Please read them before you buy.
''')

TERMS = [
('about', 'About these terms', md(f'''
### Who we are
imoves active education ltd ("imoves", "we", "us") is registered in England and Wales under company number 07234665. Our registered office is 109 Rustlings Road, Sheffield, S11 7AB, and our VAT number is 990 2257 12. General enquiries: {INFO}. Accounts and cancellations: {ACCOUNTS}.

### Our agreement with you
These terms, together with your order, invoice or order confirmation, form the agreement between you and imoves. If they conflict, the order, invoice or confirmation applies first, then Schedule 1 for data processing, then these terms. A separate written agreement signed by both parties takes priority where it says so.

You accept these terms when you place an order, pay an invoice, start a subscription or free trial, or use the platform. If you act for a school, trust or other organisation, you confirm that you are authorised to agree these terms on its behalf.

### Organisational customers and consumers
Some parts of these terms apply differently depending on who you are:

- An **organisational customer** is a school, academy trust, local authority, other organisation, or an individual buying for their own business, such as a self-employed coach or tutor.
- A **consumer** is an individual who buys a subscription for themselves, mainly for purposes outside a trade or business. We treat a teacher who buys an individual subscription and pays for it personally as a consumer.

Consumers have legal rights that these terms do not affect. Section 8 applies only to organisational customers and section 9 only to consumers. Parts of sections 7, 13 and 16 also differ, as they say.

### Definitions
- **Authorised user**: a person you allow to use your subscription, within the limits of your licence.
- **School administrator**: an authorised user given rights to manage other users' access for an organisational customer.
- **Resources**: the lessons, videos, music, documents and other materials on the platform.
''')),

('subscriptions', 'Subscriptions and licences', md('''
We offer these types of subscription:

- **School subscription**: for one school or site. Staff at that school may be authorised users, within any user limits shown in your order.
- **Trust or multi-school subscription**: for the schools named in your order or agreed in writing.
- **Individual teacher subscription**: for one named teacher only.

Your order or invoice shows the products, subscription period and fees. Free trials last for the period shown when you sign up.

**Free membership.** When a subscription or free trial ends, its users' accounts move to our free membership level, with access to our free resources only. Nobody is charged unless they choose to subscribe. You can ask us to close an account at any time.

During your subscription, we grant you a non-exclusive, non-transferable licence for your authorised users to view, stream, download and print the resources for teaching and related purposes within your school, schools or, for an individual subscription, your own teaching.
''')),

('permitted-use', 'Permitted use and intellectual property', md('''
All intellectual property in the imoves website, platform and resources, including lessons, videos, music, text, graphics and trade marks, belongs to imoves or our licensors. Your subscription gives you a licence to use them, not ownership.

Unless we agree in writing, you must not:

- share resources, downloads or sign-in details with anyone outside the licensed school, schools or, for an individual subscription, anyone else at all;
- publish resources on a website, social media, a shared drive open to others or any other public platform;
- sell, rent, sub-license or otherwise use the resources commercially;
- remove copyright or trade mark notices; or
- copy, scrape or download resources in bulk, including by automated means.

Feedback and materials you send us remain yours. You allow us to use them for the purpose you sent them, and to improve our resources from any feedback. We gain no ownership of your school's own materials or personal information.
''')),

('accounts', 'Accounts and access', md('''
Each authorised user must have their own account and keep their sign-in details confidential. Accounts must not be shared.

Organisational customers are responsible for deciding who has access, giving school administrator rights only to staff who need them, keeping their list of users up to date, and removing access promptly when staff leave.

Tell us straight away if you think an account has been misused or sign-in details have been disclosed. To protect accounts, we may introduce additional sign-in checks or other security measures.

We may suspend an account where we reasonably believe it is necessary for security, to prevent misuse, or because of a serious breach of these terms. Where we can, we will tell you first.
''')),

('acceptable-use', 'Acceptable use', md('''
You may use imoves to support teaching, physical activity, PE, dance, active learning and related school activities within your licence. You must not use the website, platform or resources:

- in any unlawful, fraudulent, harmful or misleading way;
- to introduce viruses or other harmful code;
- to try to access our systems or another user's account without permission; or
- in a way that damages or disrupts the service for others.
''')),

('teaching', 'Teaching, supervision and safety', md('''
imoves resources support qualified teaching. They do not replace the professional judgement of the school and its staff.

The school or organisation, and the teacher delivering an activity, are responsible for:

- deciding whether an activity suits the children taking part, taking account of their age, ability, additional needs and any medical or safety information;
- checking that the space and any equipment are safe and suitable;
- supervising children appropriately throughout; and
- making sure that staff delivering activities have the training or qualifications their employer requires.
''')),

('fees', 'Fees, invoicing and payment', md('''
Fees are as shown on your order, invoice or order confirmation, plus VAT where it applies.

**Organisational customers paying by invoice.** Payment is due within 14 days of the invoice date, unless we agree different terms in writing. For annual subscriptions that renew, we normally send the renewal invoice about one month before the renewal date, and payment is due within 14 days of the renewal date.

**Card payments.** Subscriptions paid by card through our payment provider are charged at the start of each subscription period, at the interval you choose when you buy, such as monthly or annually.

**Late payment by organisational customers.** If an invoice is not paid when due, we may claim statutory interest and compensation under the Late Payment of Commercial Debts (Interest) Act 1998. If an invoice remains unpaid more than 30 days after its due date, we may also charge a reasonable administration fee of up to £100 to cover the extra cost of recovering it. These charges do not apply to consumers.

If fees are overdue, we may suspend access until they are paid. Suspension does not cancel amounts already due.
''')),

('renewal', 'Renewal and cancellation for organisational customers', md(f'''
**Renewal.** Annual subscriptions paid by invoice renew automatically for a further year at the end of each subscription period, unless you tell us in writing before the renewal date that you do not want to renew. Our renewal invoice, sent about one month before, is a reminder; the deadline for telling us is still the renewal date. Card subscriptions renew at the interval you chose until cancelled.

**How to cancel a renewal.** Email {ACCOUNTS} before the renewal date. If we do not hear from you before then, the subscription renews and the renewal fee is payable. Please keep your contact and billing details up to date, and tell us promptly if a renewal notice has gone to an old address.

**Cancelling a new subscription.** For a new subscription bought directly from us by invoice, you may cancel within 14 days of the invoice date by emailing {ACCOUNTS}, unless we have agreed otherwise in writing. This is a right we offer, in addition to any rights you have by law.
''')),

('consumers', 'Renewal and cancellation for consumers', md(f'''
This section applies only to consumers (see section 1).

**Your right to cancel a new subscription.** You may cancel within 14 days of the day you buy, without giving a reason. If you ask for access to start straight away during those 14 days, and confirm that you understand you will then lose the right to cancel, you will not be able to cancel under this paragraph once you start using the subscription.

**Renewal.** Your subscription renews automatically at the end of each subscription period, at the interval you chose, unless you cancel. Before a renewal, we will send you the reminders that consumer law requires, including the renewal date and price.

**Cancelling at any time.** You can stop your subscription renewing at any time before the renewal date, through your account or the payment provider's instructions given when you bought, or by emailing {ACCOUNTS}. You will keep access until the end of the period you have paid for.

**Refunds.** Where you cancel within a period in which the law gives you a right to cancel, we will refund you within 14 days, using the payment method you used, less any deduction the law allows for access you have already had.

Consumer law gives you further rights, for example if the resources are faulty or not as described. Nothing in these terms affects them.
''')),

('ending', 'Suspension and termination', md('''
We may suspend or end your subscription if you seriously breach these terms, or breach them and do not put things right within a reasonable period after we ask you to. Unless the breach makes it inappropriate, we will warn you first.

You may end the agreement if we seriously breach these terms and do not put things right within a reasonable period after you ask us to.

When a subscription ends, its authorised users lose access to the subscription's resources, and their accounts move to free membership. Fees are not refunded when a subscription ends because of your breach, except where the law requires. What happens to personal information at the end is set out in our Privacy Policy and, for organisational customers, in Schedule 1.
''')),

('availability', 'Availability, maintenance and changes to the service', md('''
We aim to keep the platform available, but we do not guarantee that it will always be available or free from errors. Access may be interrupted for maintenance, updates, security work, problems with the hosting and infrastructure services we rely on, or events outside our reasonable control. Where we can, we schedule planned maintenance to limit disruption to the school day.

We develop our resources and platform continually. We may update, reorganise, replace or withdraw individual resources and features, and change the systems and suppliers we use. If a change substantially reduces what you have paid for, we will tell you, and you may end your subscription and receive a refund of fees paid for the period after the change.
''')),

('data-protection', 'Data protection', md('''
Each party will comply with UK data protection law, including the UK GDPR and the Data Protection Act 2018.

For organisational customers, the customer is the controller of the personal information of its authorised users that we process to provide the subscription, and imoves is its processor. **Schedule 1 forms part of these terms** and sets out how we process that information.

imoves is the controller of personal information used for its own purposes, such as billing, customer relationships and marketing, and of information about consumers and their accounts. Our {Privacy Policy>>/privacy-policy/} explains how we use it.

The platform does not require any pupil information. Customers must not upload pupil information or special category information to the platform unless we have agreed in writing that a feature requires it and how it will be protected.
''')),

('liability', 'Liability', md('''
Nothing in these terms limits liability for death or personal injury caused by negligence, for fraud or fraudulent misrepresentation, or for anything else that cannot be limited by law.

**Organisational customers.** We are not liable for indirect or consequential loss, or for loss of profit, revenue, savings or opportunity. Liability for data protection matters is subject to the parties' obligations under data protection law and Schedule 1.

**Consumers.** We are responsible for loss you suffer that is a foreseeable result of our breaching these terms or failing to use reasonable care and skill. We are not responsible for loss that was not foreseeable, or for business losses, as the subscription is for your own use. If digital content we supply damages your device or other digital content because we did not use reasonable care and skill, we will repair the damage or pay you compensation.
''')),

('changes', 'Changes to these terms', md('''
We may change these terms, for example to reflect changes in the law, our services or our suppliers. The current version is always on this page.

Changes apply to your subscription from your next renewal. We will tell you about material changes before your renewal date, so you can decide whether to continue. We may make changes sooner where the law, a regulator or a security issue requires; if such a change is significant and to your disadvantage, you may end your subscription and receive a refund for the period after the change.
''')),

('general', 'General', md('''
**Suppliers and subcontractors.** We may use suppliers and subcontractors, including hosting, database and other infrastructure providers, to provide the service. Sub-processors of personal information are covered by Schedule 1.

**Transfer.** We may transfer our rights and obligations to another organisation, for example if our business is sold, and will tell you if we do; it will not reduce your rights. You may not transfer your subscription without our written consent, except where a school changes its name or legal structure and we agree that the subscription continues.

**Notices.** We will send notices to the main contact email address we hold for you. Please send notices to us by email to {info@imoves.com>>mailto:info@imoves.com}, or to {annette@imoves.com>>mailto:annette@imoves.com} for accounts and cancellations.

**Events outside our control.** We are not responsible for delays or failures caused by events outside our reasonable control.

**Entire agreement.** This agreement replaces any earlier discussions or statements about your subscription. This does not limit liability for fraudulent misrepresentation.

**Third parties.** Only you and imoves may enforce these terms.

**Severability.** If a court finds part of these terms invalid, the rest continues to apply.

**Approvals and accreditations.** We may refer to approvals, accreditations and memberships, such as approval of our PE curriculum by the Association for Physical Education (afPE), only while they are current.
''')),

('law', 'Law and jurisdiction', md('''
These terms are governed by the law of England and Wales, and the courts of England and Wales have jurisdiction over any dispute. If you are a consumer living in Scotland or Northern Ireland, you may also bring proceedings in your local courts.
''')),

('schedule-1', 'Schedule 1: Data processing for organisational customers', md(f'''
This schedule sets out the terms required by Article 28 of the UK GDPR. It forms part of the agreement between imoves and each organisational customer and applies whenever imoves processes personal information as the customer's processor. "Customer" here means the organisational customer, as controller. Terms used here, such as personal data, processing and personal data breach, have the meaning given in the UK GDPR.

### 1. Details of the processing
| Item | Details |
| Subject matter | Providing the imoves platform and related support under the customer's subscription |
| Duration | The subscription period, and afterwards until the accounts move to free membership or are deleted under paragraph 10 |
| Nature and purpose | Creating and managing user accounts; signing users in; providing access to resources; recording and reporting platform usage to the customer; providing support; keeping the platform secure |
| Data subjects | The customer's staff and other authorised users, including school administrators |
| Personal data | Name, work email address, school or trust, role, user ID, account status and permissions, sign-in and usage records, technical data such as IP address and device information, and support correspondence |
| Special category data | None. The platform is not designed for special category data or pupil information |

### 2. The customer's responsibilities
The customer is responsible for having a lawful basis for the processing, for giving its users the privacy information they need, for the accuracy of the information it provides, and for not uploading pupil information or special category data unless agreed under section 12 of these terms.

### 3. Instructions
imoves will process the personal data only on the customer's documented instructions, unless the law requires otherwise, in which case imoves will tell the customer first unless the law prevents it. The customer's instructions are these terms, its use of the platform's account settings, and any further written instructions agreed between the parties. imoves will tell the customer if it believes an instruction breaks data protection law.

### 4. Confidentiality
imoves will make sure that everyone it authorises to process the personal data is bound by a duty of confidentiality.

### 5. Security
imoves will take appropriate technical and organisational measures to protect the personal data, as required by Article 32 of the UK GDPR, taking account of the nature of the data and the risks to it. imoves will review those measures as the service develops.

### 6. Sub-processors
The customer gives imoves general authorisation to use sub-processors. The current sub-processors are listed in the imoves {{Privacy Policy>>/privacy-policy/#providers}}.

imoves will give the customer at least 30 days' notice of any intended addition or replacement of a sub-processor, by email to the customer's main contact and by updating that list. The customer may object, on reasonable data protection grounds, by emailing {ACCOUNTS} within 14 days of the notice. The parties will discuss the objection in good faith. If it cannot be resolved, the customer may end its subscription by notice before the change takes effect and receive a refund of fees paid for the remaining subscription period.

imoves will put a written contract in place with each sub-processor that imposes data protection obligations equivalent to those in this schedule, and remains responsible to the customer for each sub-processor's performance.

### 7. International transfers
imoves will transfer the personal data outside the UK only where a safeguard recognised by UK data protection law is in place, such as adequacy regulations or appropriate contractual clauses.

### 8. Personal data breaches
imoves will notify the customer without undue delay after becoming aware of a personal data breach affecting the personal data. It will give the customer the information it reasonably needs to meet its own obligations, as that information becomes available, and will take reasonable steps to contain the breach and reduce its effects.

### 9. Assistance
Taking account of the nature of the processing and the information available to it, imoves will:

- help the customer respond to requests from individuals exercising their data protection rights, and pass on any such request it receives;
- help the customer meet its obligations on security, breach notification, data protection impact assessments and consultation with the Information Commissioner.

### 10. End of the subscription
When the subscription ends, the customer's authorised users keep their imoves accounts at free membership level, with access to free resources only. From then on, imoves holds those free membership accounts as controller under its Privacy Policy, and the customer no longer receives usage information about them. The customer should tell its staff about this.

Before the subscription ends, or at any time afterwards, the customer may instead ask imoves to delete the accounts of its authorised users, or to provide a copy of its account information in a commonly used format. imoves will do so without undue delay. Copies in routine backups are overwritten in the normal backup cycle. imoves may keep personal data where the law requires it to.

### 11. Information and audits
imoves will make available the information reasonably needed to demonstrate its compliance with this schedule. It will allow audits, including inspections, by the customer or an auditor it appoints where that information is not enough, on at least 30 days' notice, no more than once in any 12 months unless a regulator requires it or following a personal data breach, at the customer's cost, and subject to reasonable confidentiality and security conditions.

### 12. Earlier data processing terms
From the date these terms apply to a customer's subscription, this schedule replaces any earlier imoves data processing addendum for that subscription.
''')),
]

def build(slug, title, desc, intro, sections, summary=''):
    meta = f'<span>{UPDATED}</span>'
    body = S.legal_doc(title, meta, sections, intro=intro, summary=summary, draft=DRAFT)
    out = os.path.join(HERE, 'site', slug, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(S.page(f'{title} | imoves', desc, body, canonical=f'https://imoves.com/{slug}'))
    print('wrote', os.path.relpath(out, HERE))

build('privacy-policy', 'Privacy Policy',
      'How imoves active education ltd uses personal information: our role for schools, our providers, cookies, security and your rights.',
      P_INTRO, PRIVACY, P_SUMMARY)
build('terms-and-conditions', 'Terms and Conditions',
      'The terms for imoves subscriptions for schools, academy trusts and teachers, including licensing, payment, renewal, cancellation and data processing.',
      T_INTRO, TERMS)
