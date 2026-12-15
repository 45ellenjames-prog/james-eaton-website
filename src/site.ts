// Site-wide settings. Edit these to change details across every page.
export const SITE = {
  name: 'Eaton on Marketing',
  author: 'James Eaton',
  description:
    'Practical marketing strategy, trends and career lessons from James Eaton, a marketing leader with 10+ years across the UK and Middle East.',
  email: 'james@james-eaton.com',
  linkedin: 'https://www.linkedin.com/in/marketing-james-eaton/',
  // Newsletter: paste the form action URL from Buttondown, MailerLite etc.
  // e.g. 'https://buttondown.com/api/emails/embed-subscribe/YOUR-USERNAME'
  // Leave empty to show a "follow on LinkedIn" prompt instead.
  newsletterAction: 'https://assets.mailerlite.com/jsonp/2870373/forms/206927671942186176/subscribe',
};

export const PILLARS = [
  {
    name: 'Trends & Insights',
    blurb:
      'Punchy takes on what’s shaping marketing, from platform shifts to consumer behaviour, and what’s overhyped versus underrated.',
  },
  {
    name: 'Strategy & Execution',
    blurb:
      'Frameworks, campaign breakdowns and systems that have worked, built to help you move faster whether you’re in-house or agency side.',
  },
  {
    name: 'Lessons from My Career',
    blurb:
      'Real stories from leading campaigns across Dubai, the UK and beyond: the wins, the setbacks and what I wish I’d known earlier.',
  },
  {
    name: 'Marketing Toolbox',
    blurb:
      'The tools, platforms and AI workflows that actually make life easier, and which ones are worth paying for.',
  },
];

export const slugify = (s: string) =>
  s.toLowerCase().replace(/&/g, 'and').replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');

export const readingTime = (body = '') =>
  Math.max(1, Math.round(body.split(/\s+/).length / 220));

export const fmtDate = (d: Date) =>
  d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });

// A post is live when it isn't a draft and its publish date has arrived.
// Future-dated posts stay hidden until a rebuild on or after their date.
export const isLive = (p: { data: { draft?: boolean; date: Date } }) =>
  !p.data.draft && p.data.date.getTime() <= Date.now();
