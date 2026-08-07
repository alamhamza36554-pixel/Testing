export const COUNTRIES = [
  "Australia",
  "New Zealand",
  "Hong Kong",
  "China",
  "Vietnam",
  "USA",
  "Thailand",
  "Germany",
  "UK",
];

export const SERVICES_SHORT = [
  "Air Freight",
  "Ocean Freight",
  "Customs Brokerage",
  "Warehousing & 3PL",
  "Project Cargo",
  "Domestic Transport",
];

export const SERVICES = [
  {
    title: "Air Freight",
    description:
      "Express, priority and deferred options across every major trade lane — managed end-to-end by one team.",
    icon: "plane",
  },
  {
    title: "Ocean Freight",
    description:
      "FCL, LCL and specialised cargo with structured carrier selection built around your schedule, not theirs.",
    icon: "ship",
  },
  {
    title: "Customs Brokerage",
    description:
      "In-house licensed brokers handling classification, compliance and quarantine — no third-party handoffs.",
    icon: "stamp",
  },
  {
    title: "Warehousing & 3PL",
    description:
      "Storage, pick & pack and distribution from strategically located facilities, integrated with your freight.",
    icon: "warehouse",
  },
  {
    title: "Project Cargo",
    description:
      "Oversized and complex shipments with permits, route surveys and engineered loads handled for you.",
    icon: "crane",
  },
  {
    title: "Domestic & Interstate Transport",
    description:
      "Local, metro and interstate movements with full visibility from first pickup to final delivery.",
    icon: "truck",
  },
];

export const RELIABILITY_FEATURES = [
  {
    title: "Real-Time Freight Tracking",
    description:
      "Live milestone visibility on every shipment — from booking confirmation to proof of delivery, in one portal.",
  },
  {
    title: "Global Network Coverage",
    description:
      "Established agent partnerships across APAC, Europe and the Americas keep your cargo moving on every lane.",
  },
  {
    title: "24/7 Customer Support",
    description:
      "Freight doesn't keep office hours and neither do we. A real operator answers, whenever you call.",
  },
];

export const WHY_US = [
  {
    title: "One Point of Contact",
    description:
      "A single accountable operator across every leg — no chasing three vendors for one answer.",
    icon: "contact",
  },
  {
    title: "Full Supply Chain Visibility",
    description:
      "Every milestone tracked and shared, so you always know exactly where your freight is.",
    icon: "eye",
  },
  {
    title: "Compliance You Can Trust",
    description:
      "In-house licensed customs brokers keep classification, duty and quarantine airtight.",
    icon: "shield",
  },
  {
    title: "Transparent Pricing",
    description:
      "Clear, itemised quotes up front. No surprise surcharges buried in the invoice.",
    icon: "tag",
  },
  {
    title: "Fast Issue Resolution",
    description:
      "When something goes sideways, we own it — escalation paths measured in minutes, not days.",
    icon: "bolt",
  },
];

export const TESTIMONIALS = [
  {
    name: "Sarah Lindqvist",
    role: "Supply Chain Director",
    company: "NovaTech Components",
    quote:
      "They moved our entire APAC inbound program without a single missed production window. One phone call, one team, zero excuses — it genuinely changed how we plan.",
  },
  {
    name: "Daniel Okafor",
    role: "Operations Manager",
    company: "Meridian Retail Group",
    quote:
      "Customs used to be our biggest bottleneck. Their in-house brokerage cleared what our old forwarder couldn't touch, and our DC receiving schedule finally holds.",
  },
  {
    name: "Mei-Ling Chen",
    role: "Founder & CEO",
    company: "Harbourline Foods",
    quote:
      "As a growing exporter we needed a partner, not a vendor. They flagged a quarantine issue before it became a fine and re-routed the shipment overnight. That's the difference.",
  },
];

export const AIRLINE_PARTNERS = [
  "Qantas Freight",
  "Cathay Cargo",
  "Singapore Airlines",
  "Emirates SkyCargo",
  "ANA Cargo",
  "Korean Air Cargo",
  "Lufthansa Cargo",
  "United Cargo",
];

export const SHIPPING_PARTNERS = [
  "Maersk",
  "MSC",
  "CMA CGM",
  "COSCO Shipping",
  "Hapag-Lloyd",
  "ONE",
  "Evergreen",
  "Yang Ming",
];

export type Article = {
  slug: string;
  title: string;
  category: "Featured" | "Company News" | "Industry News" | "Case Studies";
  date: string;
  image: string;
};

export const ARTICLES: Article[] = [
  {
    slug: "red-sea-rerouting-2026",
    title: "Red Sea rerouting: what longer transits mean for your Q4 planning",
    category: "Industry News",
    date: "Jul 28, 2026",
    image: "/assets/insight-1.jpg",
  },
  {
    slug: "new-brisbane-facility",
    title: "We've opened a new 12,000m² bonded facility in Brisbane",
    category: "Company News",
    date: "Jul 15, 2026",
    image: "/assets/insight-2.jpg",
  },
  {
    slug: "case-study-mining-equipment",
    title: "Case study: moving 280 tonnes of mining equipment to WA",
    category: "Case Studies",
    date: "Jul 02, 2026",
    image: "/assets/insight-3.jpg",
  },
  {
    slug: "air-capacity-outlook",
    title: "Air freight capacity outlook: rates, lanes and peak-season risk",
    category: "Featured",
    date: "Jun 20, 2026",
    image: "/assets/insight-4.jpg",
  },
  {
    slug: "customs-tariff-changes",
    title: "2026 tariff classification changes every importer should know",
    category: "Industry News",
    date: "Jun 08, 2026",
    image: "/assets/insight-5.jpg",
  },
  {
    slug: "case-study-cold-chain",
    title: "Case study: a cold-chain export program built in six weeks",
    category: "Case Studies",
    date: "May 26, 2026",
    image: "/assets/insight-6.jpg",
  },
];

export const FAQS = [
  {
    q: "What exactly does your company do?",
    a: "We're a full-service freight forwarder and logistics group. We manage air and ocean freight, customs brokerage, warehousing & 3PL, project cargo and domestic transport — as one accountable team, under one roof. You get a single point of contact for every leg of the journey.",
  },
  {
    q: "Which industries do you work with?",
    a: "We support importers and exporters across retail and e-commerce, manufacturing, mining and resources, food and beverage, healthcare, automotive, construction and technology. If it moves in a container, on a pallet or on a flat rack, we've likely moved it.",
  },
  {
    q: "What shipping methods do you offer?",
    a: "Air freight (express, priority and deferred), ocean freight (FCL, LCL, reefer and specialised equipment), domestic and interstate road transport, and multimodal combinations of all three — matched to your budget and deadline rather than a one-size-fits-all product.",
  },
  {
    q: "Do you handle customs clearance?",
    a: "Yes — with our own in-house licensed customs brokers, not an outsourced third party. We manage tariff classification, duty and GST calculation, compliance documentation and quarantine (biosecurity) requirements as a standard part of every international shipment.",
  },
  {
    q: "How is pricing structured?",
    a: "Every quote is itemised: freight, origin and destination charges, customs, and any accessorials are shown line by line before you book. No hidden surcharges, no surprise invoices. For regular shippers we build rate cards with agreed validity periods.",
  },
  {
    q: "Can you store and distribute our stock?",
    a: "Yes. Our warehousing & 3PL service covers short and long-term storage, pick & pack, container unpacks, labelling and distribution — fully integrated with your inbound freight so stock flows from vessel to shelf without extra coordination on your side.",
  },
  {
    q: "Can you move oversized or out-of-gauge cargo?",
    a: "That's our project cargo team's specialty. We handle over-dimensional and heavy-lift shipments end to end: permits, escorts, route surveys, engineered lifting plans and specialised equipment like flat racks, low loaders and platforms.",
  },
  {
    q: "How do I request a quote?",
    a: "Send us the basics — origin, destination, cargo description, dimensions/weight and your target dates — via the contact form or email, and a freight operator (not a bot) will come back to you within one business day with an itemised quote and recommended routing.",
  },
];

export const COMPANY_LINKS = [
  "About us",
  "Our services",
  "Industries",
  "Insights",
  "Careers",
  "Contact",
];

export const INDUSTRY_LINKS = [
  "Retail & E-commerce",
  "Manufacturing",
  "Mining & Resources",
  "Food & Beverage",
  "Healthcare & Pharma",
  "Automotive",
  "Construction",
  "Technology",
  "Agriculture",
  "Energy & Renewables",
  "Furniture & Homewares",
  "Fashion & Apparel",
];

export const SERVICE_LINKS = [
  "Air Freight",
  "Ocean Freight (FCL)",
  "Ocean Freight (LCL)",
  "Customs Brokerage",
  "Quarantine & Biosecurity",
  "Warehousing",
  "Pick & Pack / 3PL",
  "Project Cargo",
  "Heavy Haulage",
  "Domestic Transport",
  "Interstate Linehaul",
  "Carbon Reporting",
];
