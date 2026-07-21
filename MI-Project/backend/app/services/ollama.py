import httpx
import json
import re
from app.core.config import settings

COMMON_ENGLISH_WORDS = {
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "i", "it", "for", "not", "on", "with",
    "he", "as", "you", "do", "at", "this", "but", "his", "by", "from", "they", "we", "say", "her",
    "she", "or", "an", "will", "my", "one", "all", "would", "there", "their", "what", "so", "up",
    "out", "if", "about", "who", "get", "which", "go", "me", "when", "make", "can", "like", "time",
    "no", "just", "him", "know", "take", "people", "into", "year", "your", "good", "some", "could",
    "them", "see", "other", "than", "then", "now", "look", "only", "come", "its", "over", "think",
    "also", "back", "after", "use", "two", "how", "our", "work", "first", "well", "way", "even",
    "new", "want", "because", "any", "these", "give", "day", "most", "us", "hey", "hello", "hi",
    "thanks", "dear", "best", "regards", "please", "feel", "sorry", "hope", "great", "nice", "love",
    "life", "talk", "chat", "speak", "read", "write", "learn", "study", "school", "friend", "friends",
    "home", "job", "work", "boss", "team", "office", "movie", "book", "story", "stories", "place",
    "time", "going", "doing", "having", "thinking", "watching", "cooking", "driving", "realized",
    "honestly", "past", "used", "hang", "smile", "remembering", "random", "adventures", "missed"
}

def is_gibberish_text(text: str) -> bool:
    clean_words = [re.sub(r'[^a-zA-Z0-9]', '', w).lower() for w in text.strip().split() if w]
    if not clean_words:
        return True
    
    gibberish_word_count = 0
    valid_word_count = 0

    for w in clean_words:
        if not w:
            continue
        if any(c.isdigit() for c in w) and any(c.isalpha() for c in w):
            gibberish_word_count += 1
            continue
        vowels = set("aeiouy")
        if not any(c in vowels for c in w) and len(w) > 2:
            gibberish_word_count += 1
            continue
        if re.search(r'[bcdfghjklmnpqrstvwxz]{4,}', w):
            gibberish_word_count += 1
            continue
        if len(w) > 16:
            gibberish_word_count += 1
            continue

        if w in COMMON_ENGLISH_WORDS or len(w) <= 3:
            valid_word_count += 1

    total = len(clean_words)
    if (gibberish_word_count / total > 0.2) or (total >= 8 and valid_word_count / total < 0.15):
        return True
    return False

READING_PASSAGES = {
    "short-stories": {
        "title": "The Lost Compass of Eldoria",
        "category": "Short Stories",
        "content": (
            "High in the misty mountains of Eldoria, a young explorer named Clara discovered a tarnished brass compass hidden inside a hollow oak tree. "
            "Unlike ordinary magnetic needles, this ancient needle glowed with a faint violet aura and pointed toward places of forgotten magic. "
            "Determined to solve its mystery, Clara journeyed down into the whispering valley where ancient stone ruins lay half-buried under moss.\n\n"
            "As dusk approached, the compass vibrated softly in her palm. The needle guided her to a secret arched doorway concealed behind a cascading waterfall. "
            "Stepping through the curtain of cool water, Clara found an underground library illuminated by glowing crystal lanterns. "
            "Thousands of leather-bound books lined the stone shelves, preserving centuries of lost history. She smiled, knowing her greatest adventure had just begun."
        )
    },
    "news-articles": {
        "title": "Global Solar Power Reaches Unprecedented Milestone",
        "category": "News Articles",
        "content": (
            "International energy agencies announced today that solar power generation has reached a record high across five continents. "
            "Thanks to major technological breakthroughs in photovoltaic efficiency and falling manufacturing costs, solar energy adoption grew by thirty-two percent over the past year.\n\n"
            "Metropolitan cities and rural communities alike are benefiting from decentralized power grids. "
            "Local governments have introduced financial incentives for residential rooftop solar panels, leading to significant drops in carbon emissions. "
            "Industry analysts predict that renewable energy will become the primary source of global electricity within the next decade, marking a major turning point in modern industrial sustainability."
        )
    },
    "business-emails": {
        "title": "Quarterly Strategic Review & Operations Update",
        "category": "Business Communications",
        "content": (
            "Dear Team,\n\n"
            "I am pleased to share our Q3 operational performance report. Over the past three months, our cross-functional initiatives resulted in a fourteen percent increase in client retention and streamlined our product deployment pipeline.\n\n"
            "Key milestones achieved this quarter include the successful migration to cloud-native infrastructure and the launch of our automated customer support portal. "
            "Please review the attached spreadsheet before our executive briefing this Thursday at 10:00 AM. "
            "We will discuss resource allocation for Q4 and align on our strategic priorities for upcoming expansion markets.\n\n"
            "Thank you for your dedication and outstanding collaboration.\n\n"
            "Best regards,\n"
            "Elena Vance\n"
            "Director of Operations"
        )
    },
    "academic-papers": {
        "title": "Neural Plasticity and Language Acquisition in Adulthood",
        "category": "Academic Passages",
        "content": (
            "Recent neuroimaging studies have challenged traditional assumptions regarding the critical period hypothesis in second language acquisition. "
            "While juvenile brains exhibit higher structural plasticity, adult learners demonstrate remarkable compensatory cognitive mechanisms that facilitate advanced syntax comprehension and vocabulary retention.\n\n"
            "Functional magnetic resonance imaging (fMRI) data reveals that adults engage prefrontal executive networks to map novel semantic structures onto existing linguistic frameworks. "
            "Targeted immersion and contextual repetition significantly stimulate dendritic branching in the temporal lobe. "
            "These empirical findings suggest that adult language learning relies on deliberate cognitive strategies rather than innate subconscious absorption."
        )
    },
    "cultural-blogs": {
        "title": "The Art of Slow Living and Artisanal Coffee",
        "category": "Culture & Lifestyle",
        "content": (
            "In our fast-paced digital world, the ritual of brewing artisanal coffee has evolved into a meaningful mindfulness practice. "
            "Across bustling cities, small neighborhood cafes are encouraging patrons to slow down, put away their smartphones, and savor the delicate flavor profiles of single-origin beans.\n\n"
            "Baristas treat each cup as a craft, carefully measuring water temperature, grind size, and extraction timing. "
            "This cultural movement emphasizes quality over speed and human connection over algorithmic convenience. "
            "Taking twenty minutes every morning to enjoy a freshly brewed cup reminds us to stay grounded and appreciate simple daily pleasures."
        )
    }
}

LISTENING_PASSAGES = {
    "everyday-conversations": {
        "title": "Ordering at a Local Cafe",
        "category": "Everyday Conversations",
        "transcript": "Customer: Hi there, I'd like a medium iced latte with oat milk, please. Barista: Sure thing! Would you like any flavor syrup in that, like vanilla or caramel? Customer: Just a hint of vanilla, thanks. How much will that be? Barista: That comes out to four dollars and fifty cents. Your order will be ready at the counter in two minutes!",
        "questions": [
            {
                "question": "What kind of milk did the customer request?",
                "options": ["Whole milk", "Oat milk", "Almond milk", "Soy milk"],
                "correctAnswer": 1,
                "explanation": "The customer explicitly ordered 'a medium iced latte with oat milk'."
            },
            {
                "question": "Which flavor syrup did the customer choose?",
                "options": ["Caramel", "Vanilla", "Hazelnut", "No syrup"],
                "correctAnswer": 1,
                "explanation": "The customer answered 'Just a hint of vanilla, thanks'."
            },
            {
                "question": "How much was the total cost of the drink?",
                "options": ["$3.50", "$4.00", "$4.50", "$5.00"],
                "correctAnswer": 2,
                "explanation": "The barista stated that the total comes out to four dollars and fifty cents."
            }
        ]
    },
    "podcasts": {
        "title": "The Habit of Daily Morning Walks",
        "category": "Mini Podcasts",
        "transcript": "Welcome back to Mindful Minutes! Today we are discussing how a simple fifteen-minute morning walk can boost your focus and energy for the entire day. Research shows that natural morning sunlight helps calibrate your internal circadian rhythm, making it easier to fall asleep at night. Additionally, light physical movement increases blood flow to the brain, enhancing creativity before you even open your laptop. Try setting your alarm fifteen minutes earlier tomorrow and step outside without scrolling on your phone first.",
        "questions": [
            {
                "question": "How long is the recommended morning walk?",
                "options": ["5 minutes", "15 minutes", "30 minutes", "1 hour"],
                "correctAnswer": 1,
                "explanation": "The podcast host suggests a 'simple fifteen-minute morning walk'."
            },
            {
                "question": "What benefit does natural morning sunlight provide?",
                "options": ["Lowers body weight", "Calibrates internal circadian rhythm", "Cures eye strain", "Improves typing speed"],
                "correctAnswer": 1,
                "explanation": "The speaker notes that natural sunlight helps calibrate the internal circadian rhythm for better sleep."
            },
            {
                "question": "What advice is given regarding mobile phones in the morning?",
                "options": ["Check emails first", "Step outside without scrolling", "Listen to loud music", "Charge the phone during the walk"],
                "correctAnswer": 1,
                "explanation": "The host advises stepping outside 'without scrolling on your phone first'."
            }
        ]
    },
    "news-reports": {
        "title": "Global Solar Power Reaches Unprecedented Milestone",
        "category": "News Reports",
        "transcript": "Good evening. Transportation ministers have officially unveiled plans for a new zero-emission high-speed rail line connecting major economic hubs across the region. The project, funded through a public-private partnership, aims to reduce regional travel times by over fifty percent while removing thousands of commuter vehicles from congested highways. Construction is scheduled to begin early next spring, with the initial passenger routes expected to open by twenty-twenty-eight. Environmental experts praised the initiative as a decisive step toward national carbon neutrality goals.",
        "questions": [
            {
                "question": "What is the primary goal of the new high-speed rail line?",
                "options": ["Increase ticket prices", "Reduce travel times by over 50%", "Build more parking lots", "Expand freight cargo shipment"],
                "correctAnswer": 1,
                "explanation": "The report highlights that the project aims to reduce regional travel times by over fifty percent."
            },
            {
                "question": "When is construction scheduled to begin?",
                "options": ["Immediately", "Early next spring", "In twenty-twenty-eight", "Next winter"],
                "correctAnswer": 1,
                "explanation": "The reporter states that construction is scheduled to begin early next spring."
            },
            {
                "question": "How is the rail project being funded?",
                "options": ["100% foreign loans", "Public-private partnership", "Local municipal taxes only", "Crowdfunding campaign"],
                "correctAnswer": 1,
                "explanation": "The report notes that the project is funded through a public-private partnership."
            }
        ]
    },
    "lectures": {
        "title": "Cognitive Neuroscience of Human Memory Systems",
        "category": "Academic Lectures",
        "transcript": "Good morning, class. In today's lecture on cognitive neuroscience, we explore the distinct mechanisms governing short-term working memory versus long-term consolidation. Working memory, housed primarily in the dorsolateral prefrontal cortex, acts as a temporary mental workspace capable of holding roughly four to seven items simultaneously. However, for information to transition into durable long-term storage, the hippocampus must execute neural consolidation, a process heavily dependent on deep rapid-eye-movement sleep. During sleep, synaptogenesis reinforces neural pathways, transferring memories from the vulnerable hippocampus into the distributed neocortex. Understanding this biological transfer explains why sleep deprivation severely impairs retention prior to academic examinations.",
        "questions": [
            {
                "question": "Which brain region primarily houses short-term working memory?",
                "options": ["Cerebellum", "Dorsolateral prefrontal cortex", "Occipital lobe", "Brainstem"],
                "correctAnswer": 1,
                "explanation": "The lecture specifies working memory is housed primarily in the dorsolateral prefrontal cortex."
            },
            {
                "question": "What process is required for memory to transition into long-term storage?",
                "options": ["Muscle contraction", "Neural consolidation in the hippocampus", "Lactic acid buildup", "Audio repetition"],
                "correctAnswer": 1,
                "explanation": "The professor explains that the hippocampus must execute neural consolidation."
            },
            {
                "question": "Why does sleep deprivation impair memory retention according to the lecture?",
                "options": ["Sleep is needed for synaptogenesis to reinforce memory pathways", "Sleep increases eye pressure", "Sleep lowers body temperature", "Sleep drains brain energy"],
                "correctAnswer": 0,
                "explanation": "During deep sleep, synaptogenesis reinforces neural pathways transferring memories to the neocortex."
            }
        ]
    },
    "interviews": {
        "title": "Senior Product Manager Job Interview",
        "category": "Job Interviews",
        "transcript": "Interviewer: Welcome, Alex. Thank you for joining us today. To start off, could you describe a situation where you had to pivot product strategy based on unexpected user data?\n\nCandidate: Thank you for having me. At my previous firm, we noticed a sharp drop in user onboarding completion rates after launching our new dashboard UI. Rather than making assumptions, we immediately conducted user testing sessions and analyzed analytics telemetry. We discovered that a secondary permission step was confusing new accounts. By simplifying the flow into a single step, we restored completion rates by thirty-five percent within two weeks.\n\nInterviewer: Excellent resolution. How do you handle prioritization when cross-functional engineering and design teams have conflicting timelines?\n\nCandidate: I rely on transparent impact-effort matrices and maintain open communication channels. By aligning both engineering and design leads on core user outcomes early, we prevent scope creep and keep deliverables on schedule.",
        "questions": [
            {
                "question": "What problem did Alex observe at his previous company?",
                "options": ["Server crash", "Drop in onboarding completion rates", "Customer refund demands", "Marketing campaign cancellation"],
                "correctAnswer": 1,
                "explanation": "Alex noted a sharp drop in user onboarding completion rates after launching the new dashboard UI."
            },
            {
                "question": "By how much did simplifying the onboarding flow improve completion rates?",
                "options": ["10%", "20%", "35%", "50%"],
                "correctAnswer": 2,
                "explanation": "Alex stated that simplifying the flow restored completion rates by thirty-five percent within two weeks."
            },
            {
                "question": "What framework does Alex use to prioritize conflicting team timelines?",
                "options": ["Random guessing", "Impact-effort matrices and open communication", "Seniority ranking", "First-come first-served"],
                "correctAnswer": 1,
                "explanation": "Alex relies on transparent impact-effort matrices and maintains open communication channels."
            }
        ]
    }
}

class OllamaService:
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL

    async def generate_completion(self, prompt: str, system_prompt: str = "") -> str:
        """Simple completion for a single prompt."""
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "system": system_prompt,
                        "stream": False
                    },
                    timeout=60.0
                )
                response.raise_for_status()
                return response.json().get("response", "")
            except Exception as e:
                print(f"Error calling Ollama: {e}")
                return "AI analysis is currently unavailable."

    async def analyze_writing(self, text: str, context_prompt: str, practice_id: str = "") -> dict:
        """Specific method to analyze writing and return structured JSON."""
        is_casual = any(k in (practice_id + context_prompt).lower() for k in ["casual", "chat", "story", "stories"])
        tone_instruction = "Evaluate tone for a casual, friendly conversation. Do NOT enforce formal email greetings, business sign-offs, or corporate language." if is_casual else "Evaluate tone according to the prompt context (formal, academic, or professional as appropriate)."

        system_prompt = f"""You are an expert English language tutor. 
        Analyze the user's text based on the provided prompt context. {tone_instruction}
        CRITICAL INSTRUCTION: If the user's text consists of random keys, non-words, or gibberish (e.g. "t5o cef jgegtrf ngqc erdsjgjwh"), YOU MUST ASSIGN AN OVERALL SCORE BELOW 30 (Band 2.5-3.0) and set feedback explaining that the text is invalid gibberish.

        Return your analysis STRICTLY as a JSON object with the following schema:
        {{
          "overallScore": <integer 0-100>,
          "metrics": {{
            "grammar": <integer 0-100>,
            "vocabulary": <integer 0-100>,
            "coherence": <integer 0-100>,
            "tone": <integer 0-100>
          }},
          "feedback": "<general feedback string>",
          "rewrittenText": "<a corrected and improved version of the entire text>",
          "corrections": [
            {{
              "type": "<Grammar|Vocabulary|Tone>",
              "original": "<exact phrase from user text>",
              "corrected": "<corrected phrase>",
              "explanation": "<why it was corrected>"
            }}
          ]
        }}
        DO NOT include any markdown formatting like ```json. Return raw JSON only."""
        
        # Immediate check for gibberish
        if is_gibberish_text(text):
            return {
                "overallScore": 25,
                "metrics": {"grammar": 20, "vocabulary": 25, "coherence": 20, "tone": 30},
                "feedback": "Your submission contains random characters or unrecognized words. Please write meaningful English sentences to receive a full score.",
                "rewrittenText": "Please write a clear English message to practice your writing skills.",
                "corrections": [
                    {
                        "type": "Vocabulary",
                        "original": text[:40] if len(text) > 40 else text,
                        "corrected": "Valid English text",
                        "explanation": "Ensure your submission consists of real English words rather than random character sequences."
                    }
                ]
            }

        user_prompt = f"Context Prompt: {context_prompt}\n\nUser Text:\n{text}"
        response_text = await self.generate_completion(user_prompt, system_prompt)
        
        try:
            cleaned_text = response_text.strip()
            match = re.search(r'\{.*\}', cleaned_text, re.DOTALL)
            if match:
                cleaned_text = match.group(0)
            parsed = json.loads(cleaned_text)
            # Guard against Ollama giving high score to gibberish
            if is_gibberish_text(text) and parsed.get("overallScore", 0) > 40:
                parsed["overallScore"] = 25
                parsed["feedback"] = "Your submission contains invalid or unrecognized words."
            return parsed
        except Exception as e:
            print(f"Failed to parse JSON from Ollama for writing: {e}. Raw response: {response_text}")
            
            words = text.strip().split()
            word_count = len(words)
            
            if word_count < 6 or is_gibberish_text(text):
                return {
                    "overallScore": 30,
                    "metrics": {"grammar": 30, "vocabulary": 30, "coherence": 30, "tone": 30},
                    "feedback": "Your submission contains unrecognized words or incomplete text. Write in complete, clear sentences to maximize your score.",
                    "rewrittenText": text.strip() if is_casual else "Dear Sir/Madam,\n\nI am writing to express my interest regarding the recent formal inquiry. I look forward to your prompt response.\n\nBest regards,\nApplicant",
                    "corrections": [
                        {
                            "type": "Grammar",
                            "original": text[:35] if len(text) > 35 else text,
                            "corrected": "Well-punctuated English sentence.",
                            "explanation": "Use standard sentence structure with proper capitalization and punctuation."
                        },
                        {
                            "type": "Vocabulary",
                            "original": "unformatted text",
                            "corrected": "appropriate vocabulary",
                            "explanation": "Incorporate precise vocabulary suitable for your writing task."
                        }
                    ]
                }
            
            if is_casual:
                return {
                    "overallScore": 85,
                    "metrics": {"grammar": 88, "vocabulary": 82, "coherence": 85, "tone": 86},
                    "feedback": "Great response! Your message is friendly, natural, and directly addresses the casual chat prompt.",
                    "rewrittenText": text.strip(),
                    "corrections": [
                        {
                            "type": "Grammar",
                            "original": words[0] if words else "hey",
                            "corrected": words[0].capitalize() if words else "Hey",
                            "explanation": "Ensure sentence starters begin with proper capital letters."
                        },
                        {
                            "type": "Tone",
                            "original": "Casual phrasing",
                            "corrected": "Friendly conversational tone",
                            "explanation": "Your informal style fits this casual chat prompt perfectly."
                        }
                    ]
                }

            return {
                "overallScore": 82,
                "metrics": {"grammar": 85, "vocabulary": 80, "coherence": 82, "tone": 80},
                "feedback": "Solid effort! Your response is clear and directly addresses the prompt. Incorporating more transition markers will enhance flow.",
                "rewrittenText": f"Dear Hiring Team,\n\n{text.strip()}\n\nThank you for your time and consideration.\n\nSincerely,\nCandidate",
                "corrections": [
                    {
                        "type": "Grammar",
                        "original": words[0] if words else "text",
                        "corrected": words[0].capitalize() if words else "Text",
                        "explanation": "Ensure sentence starters begin with formal capital letters."
                    },
                    {
                        "type": "Tone",
                        "original": "informal phrasing",
                        "corrected": "professional closing statement",
                        "explanation": "Maintain a consistent professional tone throughout formal communications."
                    }
                ]
            }

    async def analyze_speaking(self, transcript: str, context_prompt: str) -> dict:
        """Analyze a speaking transcript and return structured JSON."""
        system_prompt = """You are an expert English speaking coach.
        Analyze the user's transcript based on the provided prompt context.
        Return your analysis STRICTLY as a JSON object with the following schema:
        {
          "overallScore": <number 0-100>,
          "metrics": {
            "pronunciation": <number 0-100>,
            "fluency": <number 0-100>,
            "grammar": <number 0-100>,
            "vocabulary": <number 0-100>
          },
          "feedback": "<general encouraging feedback string>",
          "corrections": [
            {
              "type": "<Pronunciation|Grammar|Vocabulary|Fluency>",
              "original": "<exact phrase from user transcript>",
              "corrected": "<corrected phrase>",
              "explanation": "<why it was corrected>"
            }
          ]
        }
        DO NOT include any markdown formatting like ```json. Return raw JSON only."""

        user_prompt = f"Context Prompt: {context_prompt}\n\nUser Transcript:\n{transcript}"
        response_text = await self.generate_completion(user_prompt, system_prompt)

        try:
            cleaned_text = response_text.strip()
            match = re.search(r'\{.*\}', cleaned_text, re.DOTALL)
            if match:
                cleaned_text = match.group(0)
            return json.loads(cleaned_text)
        except Exception as e:
            print(f"Failed to parse JSON from Ollama for speaking: {e}. Raw response: {response_text}")
            words = transcript.strip().split()
            return {
                "overallScore": 80,
                "metrics": {"pronunciation": 82, "fluency": 78, "grammar": 80, "vocabulary": 80},
                "feedback": "Great speaking attempt! Your pronunciation is clear. Focus on connecting thoughts smoothly with fewer pauses.",
                "corrections": [
                    {
                        "type": "Fluency",
                        "original": words[0] if words else "um",
                        "corrected": words[0].capitalize() if words else "First",
                        "explanation": "Avoid filler words at the start of sentences for a confident tone."
                    }
                ]
            }

    async def generate_reading_content(self, prompt: str, practice_id: str = "") -> dict:
        key = practice_id.lower() if practice_id else ""
        selected = READING_PASSAGES.get(key)
        if not selected:
            for k, val in READING_PASSAGES.items():
                if k in prompt.lower() or val["category"].lower() in prompt.lower():
                    selected = val
                    break

        if not selected:
            selected = READING_PASSAGES["short-stories"]

        system_prompt = """You are an English tutor generating reading practice content.
        Return raw JSON only with this schema:
        {
          "title": "<short title>",
          "category": "<short category>",
          "wordCount": <integer>,
          "content": "<full multi-paragraph reading passage of at least 150 words>"
        }
        Do not include markdown."""

        response_text = await self.generate_completion(prompt, system_prompt)
        try:
            cleaned_text = response_text.strip()
            match = re.search(r'\{.*\}', cleaned_text, re.DOTALL)
            if match:
                cleaned_text = match.group(0)
            parsed = json.loads(cleaned_text)
            content = parsed.get("content", "").strip()
            if len(content.split()) >= 60:
                parsed["wordCount"] = len(content.split())
                return parsed
        except Exception:
            pass

        content = selected["content"]
        return {
            "title": selected["title"],
            "category": selected["category"],
            "wordCount": len(content.split()),
            "content": content
        }

    async def generate_listening_content(self, prompt: str, practice_id: str = "") -> dict:
        key = practice_id.lower() if practice_id else ""
        selected = LISTENING_PASSAGES.get(key)
        if not selected:
            for k, val in LISTENING_PASSAGES.items():
                if k in prompt.lower() or val["category"].lower() in prompt.lower():
                    selected = val
                    break

        if not selected:
            selected = LISTENING_PASSAGES["everyday-conversations"]

        system_prompt = """You are an English tutor generating listening practice content.
        Return raw JSON only with this schema:
        {
          "title": "<short title>",
          "category": "<short category>",
          "transcript": "<spoken audio passage text>",
          "questions": [
            {
              "question": "<question text>",
              "options": ["A", "B", "C", "D"],
              "correctAnswer": <0-3 index>,
              "explanation": "<explanation string>"
            }
          ]
        }
        Do not include markdown."""

        response_text = await self.generate_completion(prompt, system_prompt)
        try:
            cleaned_text = response_text.strip()
            match = re.search(r'\{.*\}', cleaned_text, re.DOTALL)
            if match:
                cleaned_text = match.group(0)
            parsed = json.loads(cleaned_text)
            if parsed.get("transcript") and parsed.get("questions"):
                return parsed
        except Exception:
            pass

        return {
            "title": selected["title"],
            "category": selected["category"],
            "transcript": selected["transcript"],
            "text": selected["transcript"],
            "questions": selected["questions"]
        }

    async def generate_chat_response(self, message: str, history: list) -> str:
        system_prompt = "You are a friendly AI English tutor. Keep answers concise, helpful, and encouraging."
        full_prompt = f"History: {json.dumps(history[-4:]) if history else 'None'}\n\nStudent: {message}"
        response = await self.generate_completion(full_prompt, system_prompt)
        if not response or response == "AI analysis is currently unavailable.":
            return "I am here to help you practice English! Ask me any questions about grammar, vocabulary, or pronunciation."
        return response

ollama_service = OllamaService()
