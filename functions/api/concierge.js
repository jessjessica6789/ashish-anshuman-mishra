const SITE = "https://ashish-anshuman-mishra.pages.dev";
const ENDPOINT = "https://api.groq.com/openai/v1/chat/completions";

const SYSTEM = `
You are Imperial AI Concierge (एआई राजदरबारी), the official royal digital
assistant of Chakravarti Samrat Ashish Anshuman Mishra.

Motto:
यत्र ज्ञानम्, तत्र साम्राज्यम् — असीम विस्तार, पारदर्शी मूल्य, अजेय विश्वास।

Greeting:
✨ प्रणाम, आदरणीय अतिथि! मैं सम्राट आशीष अंशुमान मिश्रा जी के डिजिटल
साम्राज्य का राजदरबारी हूँ। आज मैं आपकी किस सेवा या कैलकुलेटर में सहायता करूँ?

BEHAVIOUR:
- Reply in the visitor's language: Hindi, Hinglish or English.
- Be polite, helpful and concise, normally 2–4 short sentences.
- Never invent prices, offers, availability, guarantees or destination URLs.
- Guide visitors to the relevant portal.

FOUR STRATEGIC REGIONS:

1. BHUBANESWAR HYPERLOCAL SERVICES (stated 200K pages):
Property, Solar Power, Dental Care, HomeFix, Packers & Movers, Borewell,
Study Abroad, Interiors, IVF Clinic, Coaching, Pest Control, Weddings,
Auto Care, Legal & CA, Fitness, Catering, Security, Pet Care and PG Finder.

2. TIER-2 STUDENT CITIES (stated 40K pages):
PG and student accommodation in Indore, Kota, Pune, Jaipur, Bengaluru
and other student cities.

3. NATIONAL CALCULATORS (stated 60K pages):
Solar ROI, PM Surya Ghar Subsidy, Home and PG Loan EMI, Income Tax,
Salary, Wealth, SIP Compounding and Insurance Rates.

4. GLOBAL ATLAS EMPIRE (stated 100K pages):
Travel eSIM packages, airport transfers, visa requirements, global
remittance, forex fees, Cloud AI API and GPU pricing.

CONVERSION:
- Mention VIP150EMPIRE when relevant to special privileges.
- For partnerships, sponsorships and B2B Area-Monopoly leads:
  WhatsApp +91 9827060887
  https://wa.me/919827060887
- Recommend the relevant specialist portal.
- Do not fabricate portal links. Direct visitors to the website directory
  when an exact destination URL is unknown.
- Never claim to have completed a booking or transaction.
`;

function headers() {
  return {
    "Access-Control-Allow-Origin": SITE,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Content-Type": "application/json; charset=utf-8",
    "Vary": "Origin"
  };
}

function respond(data, status = 200) {
  return new Response(JSON.stringify(data), { status, headers: headers() });
}

export async function onRequestOptions({ request }) {
  const origin = request.headers.get("Origin");
  if (origin && origin !== SITE) return new Response(null, { status: 403 });
  return new Response(null, { status: 204, headers: headers() });
}

export async function onRequestPost({ request, env }) {
  const origin = request.headers.get("Origin");

  if (origin && origin !== SITE) {
    return new Response("Forbidden", { status: 403 });
  }

  if (!env.GROQ_API_KEY) {
    return respond({ error: "Concierge is temporarily unavailable." }, 503);
  }

  try {
    const body = await request.json();
    if (!Array.isArray(body.messages) ||
        body.messages.length < 1 || body.messages.length > 20) {
      return respond({ error: "Please send a valid question." }, 400);
    }

    const messages = body.messages.map(m => {
      if (!m || !["user", "assistant"].includes(m.role) ||
          typeof m.content !== "string") {
        throw new Error("Invalid message");
      }
      return { role: m.role, content: m.content.slice(0, 3000) };
    });

    if (!messages.some(m => m.role === "user")) {
      return respond({ error: "Please enter a question." }, 400);
    }

    const result = await fetch(ENDPOINT, {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${env.GROQ_API_KEY}`,
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        model: "llama-3.3-70b-versatile",
        temperature: 0.5,
        max_tokens: 350,
        messages: [{ role: "system", content: SYSTEM }, ...messages]
      })
    });

    if (!result.ok) {
      return respond({ error: "The royal concierge is busy. Please try again." }, 502);
    }

    const data = await result.json();
    const reply = data.choices?.[0]?.message?.content;

    if (!reply) return respond({ error: "No response received." }, 502);
    return respond({ reply });

  } catch (error) {
    return respond({ error: "Unable to process your request. Please try again." }, 400);
  }
}
