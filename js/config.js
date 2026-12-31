/* ============================================================
   SACRED SCENTS — SITE CONFIG
   This is the only file you need to edit for day-to-day changes.
   See SETUP.md for step-by-step instructions.
   ============================================================ */

window.SACRED_CONFIG = {

  /* ---------- 1. CONTACT + SOCIAL ---------- */
  brand: {
    email: "hello@sacredscents.com",          // TODO: your real inbox
    instagram: "https://instagram.com/",      // TODO: your handle URL
    instagramHandle: "@sacredscents",
    url: "https://sacredscents.com"           // TODO: your live domain
  },

  /* ---------- 2. STRIPE PAYMENT LINKS ----------
     Create a Stripe Payment Link for the monthly box (SETUP.md, Step 3)
     and paste the https://buy.stripe.com/... URL here.
     While a link is empty (""), that tier's button becomes a
     "Join the waitlist" button instead — so the page never breaks. */
  tiers: [
    {
      id: "monthly-box",
      name: "The Monthly Box",
      candles: 10,
      price: 55,       // Launch price through January 15, 2027. $65 from January 16, $75 from February 16 to March 15.
      perCandle: "5.50",
      blurb: "A candle for every day of the month.",
      features: [
        "10 hand-poured 4 oz candles",
        "24+ hours of burn time in each",
        "Pure sage extract in every candle",
        "The Scent Letter — origin, notes, intent",
        "Skip or cancel anytime"
      ],
      featured: true,
      stripeLink: ""   // TODO: paste Payment Link
    }
  ],

  /* ---------- 3. THIS MONTH'S DROP ----------
     Update this once a month. Keep the scent name secret until
     it ships — the mystery is the product. */
  drop: {
    number: "No. 001",
    revealed: false,                 // set true once you want to name it publicly
    name: "",                        // e.g. "Smoke & Fig Leaf" (shown only if revealed)
    teaser: "Resinous. Cold-pressed citrus peel over something older and darker underneath.",
    cutoffDay: 25                    // join by this day of the month to get the next drop
  },

  /* ---------- 4. WAITLIST / EMAIL CAPTURE ----------
     Paste a form endpoint (Formspree, Mailchimp, ConvertKit, Kit,
     Beehiiv — anything that accepts a POST).
     Leave "" and the form falls back to opening the customer's
     email client addressed to you. See SETUP.md, Step 5. */
  emailEndpoint: "",

  /* ---------- 5. PROOF NUMBERS ---------- */
  proof: {
    yearsMaking: 10
  }
};
