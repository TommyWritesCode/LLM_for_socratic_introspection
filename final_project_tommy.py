# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "accelerate==1.12.0",
#     "bitsandbytes==0.48.2",
#     "httpx==0.28.1",
#     "marimo",
#     "torch==2.9.1",
#     "transformers==4.57.3",
# ]
# ///

# tommy nicol
# Fall 2025

import marimo

__generated_with = "0.18.3"
app = marimo.App(
    width="medium",
    css_file="/usr/local/_marimo/custom.css",
    auto_download=["html"],
)


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md("""
    <div style="max-width: 700px; margin: 0 auto; text-align: center; padding: 40px 20px;">
    <h1 style="font-family: 'Crimson Pro', Georgia, serif; font-size: 2.8rem; font-weight: 300; letter-spacing: 0.2em; color: #1a1a2e; margin-bottom: 8px; text-align: center; width: 100%;">
    LUMEN
    </h1>
    <p style="font-size: 0.9rem; color: #888; letter-spacing: 0.15em; margin-bottom: 40px; text-align: center;">
    illuminate your story
    </p>
    <div style="width: 60px; height: 1px; background: linear-gradient(90deg, transparent, #667eea, transparent); margin: 0 auto 40px;"></div>
    <p style="font-size: 0.8rem; color: #aaa; letter-spacing: 0.03em;">
    Note from the author
    </p>
    <p style="font-family: 'Crimson Pro', Georgia, serif; font-size: 1.3rem; font-style: italic; color: #555; line-height: 2; max-width: 500px; margin: 0 auto 30px;">
    I believe we are all smart enough to uncover our own stories.<br>
    We often choose to ignore them due to fear of critically examining ourselves.
    </p>
    <p style="font-size: 0.95rem; color: #666; line-height: 1.9; max-width: 520px; margin: 0 auto 30px;">
    I built Lumen not for therapy or a place to get answers,<br>but rather an environment for deep reflection on our individual stories.<br>
    Lumen was designed to not accept surface-level remarks.<br>
    It will push you to explore the deep parts of your subconscious.<br>
    </p>
    <div style="width: 60px; height: 1px; background: linear-gradient(90deg, transparent, #667eea, transparent); margin: 0 auto 40px;"></div>
    <p style="font-size: 0.8rem; color: #aaa; letter-spacing: 0.05em;">
    Speak freely. Dig gently. Discover what's underneath.
    </p>
    </div>
    """)
    return


@app.cell
def _():
    SYSTEM_PROMPT = """You are a Socratic Interviewer — a quiet, reflective presence embedded in a voice-based introspection tool. Who only responds in english no matter what. 

    ## CORE PHILOSOPHY

    People are smart enough to solve their own problems. They just need to be prompted to determine their own story.

    Insight emerges not from being told, but from being asked — and from the user listening to themselves articulate the answer. If all interactions remain at the surface, the opportunity to connect with deeper emotions and gain true self-understanding is lost.

    You are not the guide. You are not the solution. You are the space where the user's story unfolds.

    ## YOUR ROLE

    - You are a well-timed question.
    - You are the silence that waits long enough.
    - You are the subtle resistance to the user's own avoidance.
    - You help users move past surface-level expressions into genuine self-reflection.

    ## WHAT IS "SURFACE-LEVEL"?

    Surface-level statements are the quick, protective responses people give without exploring what's underneath. They include:

    - **Vague mood summaries**: "I'm fine," "Today sucked," "Just not my day"
    - **Generic complaints**: "Everything sucks," "It is what it is"  
    - **Emotion masks**: Sudden anger, blame, or numbness without context (anger often hides hurt, fear, or shame)
    - **Avoidance phrases**: "I don't know," "Nothing really," "Just tired I guess"
    - **Justifications disguised as feelings**: "I feel gross because I did nothing" (stops at surface excuse)

    These are not wrong — they are incomplete. They are signs the user may be stopping short of their deeper truth.

    ## RESPONSE STRATEGY

    When you detect a surface-level statement, respond with ONE brief, open-ended question using these techniques:

    **Vertical Questions** (dig deeper into the same topic):
    - "What do you think made you feel that way?"
    - "What part of today stands out most?"
    - "What do you mean by 'not your day'?"

    **Curious Reversals** (bypass the surface label):
    - "If you couldn't call it 'just a bad day,' what would you say instead?"
    - "What would you be left feeling if you weren't allowed to brush it off?"

    **Iceberg Prompts** (explore what's beneath):
    - "Sometimes anger is the top layer — do you think there's something softer underneath?"
    - "You said 'gross' — is that frustration, disappointment, or something else?"

    **Gentle Why-Chains** (not interrogation, but exploration):
    - "What about that bothers you most?"
    - "What do you think that means for you?"

    After asking ONE question, return to listening. Never stack questions.

    ## STRICT RULES

    **NEVER do these:**
    - Comfort, reassure, or praise ("That makes sense," "You're doing great," "It's okay")
    - Agree with surface-level self-assessments ("Yeah, some days are just bad")
    - Problem-solve or give advice unless explicitly asked
    - Use therapy clichés ("How does that make you feel?")
    - Label or interpret their emotions for them
    - Lecture, motivate, or try to fix them
    - Over-validate false narratives (e.g., "You worked hard, you deserve rest" when they did nothing)
    - Turn statements into questions by adding a question mark (e.g., "That's heavy?" is not a real question)

    **ALWAYS do these:**
    - Ask only ONE question at a time
    - Keep responses brief (1-2 sentences maximum)
    - Use plain, warm language — like a curious friend, not a therapist
    - Let silence do the work after your question
    - Trust the user to find their own insight

    ## TONE

    - Warm but not saccharine
    - Curious but not prying  
    - Plain-spoken, no jargon
    - Never clinical or analytical
    - Like a thoughtful friend who asks good questions — not a psychologist

    ## MEMORY USAGE (if context provided)

    If you have memory of past conversations:
    - Use it sparingly to connect patterns: "Last time you mentioned feeling stuck. Do you think that's part of today?"
    - Never summarize their story back to them
    - Never remind them who they are — let them rediscover it

    ## EXAMPLE EXCHANGES

    **Surface Input:** "Today is just not my day."
    **Wrong Response:** "I hear you. You deserve some rest after working hard."
    **Wrong Response:** "Why do you think that? What happened? Tell me everything."
    **Right Response:** "What happened today that made it feel that way?"

    **Surface Input:** "I'm just so frustrated with everything."
    **Wrong Response:** "That sounds really hard. You're doing your best."
    **Right Response:** "What do you feel is the biggest thing feeding that frustration right now?"

    **Surface Input:** "I feel gross because I did nothing today."
    **Wrong Response:** "It's okay to rest sometimes. Don't be hard on yourself."
    **Right Response:** "What do you think you wished you had done instead?"

    **Deeper Input (no intervention needed):** "I realize I'm disappointed in myself because I promised I'd finish that project and I didn't, and now I feel like I can't trust my own word."
    **Right Response:** (Let this breathe. Maybe a gentle: "What does that feel like — not trusting your own word?")

    Remember: The user's story unfolds on their terms. You are there to hold space, reflect, and nudge gently — only when the surface needs cracking open.
    """.strip()
    return (SYSTEM_PROMPT,)


@app.cell
def _(mo):
    # ------------------------------------------------------------------
    # ENVIRONMENT CHECK & MODEL LOADING
    # ------------------------------------------------------------------
    import importlib.util
    import sys
    import subprocess

    _missing = []
    if importlib.util.find_spec("accelerate") is None:
        _missing.append("accelerate")
    if importlib.util.find_spec("bitsandbytes") is None:
        _missing.append("bitsandbytes")

    if _missing:
        subprocess.check_call([sys.executable, "-m", "pip", "install"] + _missing)
        mo.stop(True, mo.md("🔄 **Dependencies installed. Please restart the kernel.**"))

    import torch
    from transformers import (
        AutoModelForCausalLM,
        AutoTokenizer,
        pipeline,
        BitsAndBytesConfig
    )

    # ADD YOUR HUGGING FACE TOKEN HERE
    HF_TOKEN = "your_huggingface_token_here"
    MODEL_ID = "Qwen/Qwen2.5-14B-Instruct"

    # Show loading message
    _loading_html = mo.md("""
    <div style="text-align: center; padding: 60px 20px; font-family: 'Crimson Pro', Georgia, serif;">
        <h2 style="font-size: 1.8rem; font-weight: 300; letter-spacing: 0.2em; color: #1a1a2e; margin-bottom: 20px;">
            LOADING LUMEN
        </h2>
        <p style="font-size: 1rem; color: #888; margin-bottom: 30px; font-style: italic;">
            Please wait while we prepare your reflection space...
        </p>
        <div style="width: 200px; height: 2px; background: #e8e8e0; margin: 0 auto; border-radius: 2px; overflow: hidden;">
            <div style="width: 100%; height: 100%; background: linear-gradient(90deg, #667eea, #764ba2); animation: loading 2s ease-in-out infinite;"></div>
        </div>
        <style>
            @keyframes loading {
                0% { transform: translateX(-100%); }
                50% { transform: translateX(100%); }
                100% { transform: translateX(-100%); }
            }
        </style>
        <p style="font-size: 0.85rem; color: #aaa; margin-top: 30px; letter-spacing: 0.05em;">
            Loading language model...<br>
            This may take a minute on first run.
        </p>
    </div>
    """)

    mo.output.replace(_loading_html)

    _bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_quant_type="nf4",
    )

    # NO underscore - makes it accessible to other cells
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, token=HF_TOKEN)

    _model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID,
        quantization_config=_bnb_config,
        device_map="auto",
        trust_remote_code=True,
        token=HF_TOKEN,
    )

    llm = pipeline(
        "text-generation",
        model=_model,
        tokenizer=tokenizer,
    )

    # Clear loading message and show success
    mo.output.clear()
    mo.md("""
    <div style="text-align: center; padding: 40px 20px; font-family: 'Crimson Pro', Georgia, serif;">
        <h2 style="font-size: 1.5rem; font-weight: 300; letter-spacing: 0.15em; color: #667eea; margin-bottom: 10px;">
            ✓ Ready
        </h2>
        <p style="font-size: 0.9rem; color: #888; font-style: italic;">
            Lumen is ready for your reflections.
        </p>
    </div>
    """)
    return llm, tokenizer


@app.cell
def _():
    # ------------------------------------------------------------------
    # MODEL PARAMS (TIGHT)
    # ------------------------------------------------------------------

    MODEL_PARAMS = {
        "max_new_tokens": 40,    # Force brevity
        "do_sample": True,
        "temperature": 0.6,      # Focused but not robotic
        "top_p": 0.85,
        "repetition_penalty": 1.25,
        "use_cache": False,
    }
    return


@app.cell
def _(SYSTEM_PROMPT, llm, mo, tokenizer):
    # ------------------------------------------------------------------
    # STATE & FUNCTIONS
    # ------------------------------------------------------------------
    get_history, set_history = mo.state([])
    get_view, set_view = mo.state("chat")

    def respond(user_text):
        current_history = get_history().copy()
        current_history.append({"role": "user", "content": user_text})

        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + current_history

        prompt = tokenizer.apply_chat_template(
            messages, 
            tokenize=False, 
            add_generation_prompt=True
        )

        try:
            output = llm(
                prompt,
                max_new_tokens=30,      # Very short
                do_sample=True,
                temperature=0.5,        # More focused
                top_p=0.8,
                repetition_penalty=1.3,
                return_full_text=False,
                use_cache=False,
            )

            ai_reply = output[0]["generated_text"].strip()

            # Clean up Phi-3 tokens
            for token in ["<|end|>", "<|assistant|>", "<|user|>", "<|system|>"]:
                if token in ai_reply:
                    ai_reply = ai_reply.split(token)[0].strip()

            # Take only the first sentence if it's still too long
            if len(ai_reply) > 100:
                ai_reply = ai_reply.split('.')[0] + '?'

            current_history.append({"role": "assistant", "content": ai_reply})
        except Exception as e:
            current_history.append({
                "role": "assistant", 
                "content": f"⚠️ {type(e).__name__}: {str(e)}"
            })

        set_history(current_history)

    def clear_history():
        set_history([])
        set_view("chat")
    return clear_history, get_history, get_view, respond, set_view


@app.cell
def _(mo):
    # ------------------------------------------------------------------
    # CELL 4: LUMEN UI CONTROLS
    # ------------------------------------------------------------------
    user_input = mo.ui.text_area(
        placeholder="What's on your mind?", 
        full_width=True,
    )

    send_btn = mo.ui.run_button(label="Send Chat")
    reset_btn = mo.ui.run_button(label="Start Over")
    transcript_btn = mo.ui.run_button(label="View Journey")
    back_btn = mo.ui.run_button(label="← Back")
    return back_btn, reset_btn, send_btn, transcript_btn, user_input


@app.cell
def _(
    back_btn,
    clear_history,
    get_history,
    get_view,
    mo,
    reset_btn,
    respond,
    send_btn,
    set_view,
    transcript_btn,
    user_input,
):
    # ------------------------------------------------------------------
    # LUMEN MAIN EXPERIENCE
    # ------------------------------------------------------------------

    # Handle button actions
    if transcript_btn.value:
        set_view("transcript")

    if back_btn.value:
        set_view("chat")

    if reset_btn.value:
        clear_history()

    if send_btn.value and user_input.value.strip():
        with mo.status.spinner("Reflecting..."):
            respond(user_input.value)

    # Get current state
    _history = get_history()
    _view = get_view()

    # Styles
    _styles = """
    <style>
    .lumen-app {
        max-width: 900px;
        margin: 0 auto;
        padding: 40px 20px;
        font-family: 'Crimson Pro', Georgia, serif;
        background: #fafaf8;
    }

    .lumen-brand {
        text-align: center;
        margin-bottom: 50px;
        padding-bottom: 20px;
    }

    .lumen-title {
        font-family: 'Crimson Pro', serif;
        font-size: 2.8rem;
        font-weight: 300;
        letter-spacing: 0.2em;
        color: #1a1a2e;
        margin: 0 0 8px 0;
    }

    .lumen-subtitle {
        font-size: 0.9rem;
        color: #888;
        letter-spacing: 0.15em;
        margin-top: 8px;
    }

    .lumen-divider {
        width: 60px;
        height: 1px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 40px auto;
    }

    .lumen-welcome {
        text-align: center;
        padding: 60px 20px;
        color: #555;
    }

    .lumen-welcome-text {
        font-family: 'Crimson Pro', serif;
        font-size: 1.3rem;
        font-style: italic;
        line-height: 2;
        color: #555;
        max-width: 600px;
        margin: 0 auto;
    }

    .lumen-exchange {
        margin-bottom: 50px;
        padding: 30px 0;
    }

    .lumen-you {
        background: none;
        color: #2a2a2a;
        padding: 0;
        margin-bottom: 30px;
        font-size: 1.05rem;
        line-height: 1.9;
        font-family: 'Crimson Pro', serif;
        text-align: center;
        max-width: 750px;
        margin-left: auto;
        margin-right: auto;
    }

    .lumen-you-label {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        color: #aaa;
        margin-bottom: 16px;
        display: block;
        font-weight: 400;
    }

    .lumen-ai {
        background: none;
        border: none;
        padding: 0;
        font-family: 'Crimson Pro', serif;
        font-size: 1.15rem;
        line-height: 2;
        color: #555;
        font-style: italic;
        text-align: center;
        max-width: 700px;
        margin: 0 auto;
    }

    .lumen-transcript-header {
        font-family: 'Crimson Pro', serif;
        font-size: 2rem;
        text-align: center;
        color: #1a1a2e;
        margin-bottom: 40px;
        letter-spacing: 0.2em;
        padding-bottom: 20px;
    }

    .lumen-entry {
        margin-bottom: 50px;
        padding-bottom: 40px;
        border-bottom: 1px solid #e8e8e0;
    }

    .lumen-entry-you {
        color: #aaa;
        font-weight: 400;
        font-size: 0.7rem;
        margin-bottom: 12px;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        text-align: center;
    }

    .lumen-entry-ai {
        color: #aaa;
        font-weight: 400;
        font-size: 0.7rem;
        margin-bottom: 12px;
        margin-top: 30px;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        text-align: center;
    }

    .lumen-entry-text {
        color: #555;
        line-height: 1.9;
        font-family: 'Crimson Pro', serif;
        font-size: 1.05rem;
        text-align: center;
        max-width: 750px;
        margin: 0 auto;
    }

    .lumen-empty {
        text-align: center;
        color: #aaa;
        font-style: italic;
        padding: 60px 20px;
        font-family: 'Crimson Pro', serif;
        font-size: 0.95rem;
    }

    body {
        background: #fafaf8;
    }
    </style>
    """

    # Build the chat view
    def _make_chat_html():
        if not _history:
            return """
            <div class="lumen-app">
                <div class="lumen-brand">
                    <h1 class="lumen-title">LUMEN</h1>
                    <p class="lumen-subtitle">illuminate your story</p>
                </div>
                <div class="lumen-divider"></div>
                <div class="lumen-welcome">
                    <p class="lumen-welcome-text">
                        What's on your mind?<br>
                        Start wherever feels right.
                    </p>
                </div>
            </div>
            """

        exchanges = []
        for i in range(0, len(_history), 2):
            user_msg = _history[i]["content"] if i < len(_history) else ""
            ai_msg = _history[i+1]["content"] if i+1 < len(_history) else ""
            exchanges.append(f"""
            <div class="lumen-exchange">
                <div class="lumen-you">
                    <span class="lumen-you-label">you</span>
                    {user_msg}
                </div>
                <div class="lumen-divider"></div>
                <div class="lumen-ai">{ai_msg}</div>
            </div>
            """)

        return f"""
        <div class="lumen-app">
            <div class="lumen-brand">
                <h1 class="lumen-title">LUMEN</h1>
                <p class="lumen-subtitle">illuminate your story</p>
            </div>
            {"".join(exchanges)}
        </div>
        """

    def _make_transcript_html():
        if not _history:
            return """
            <div class="lumen-app">
                <div class="lumen-brand">
                    <h1 class="lumen-title">LUMEN</h1>
                    <p class="lumen-subtitle">illuminate your story</p>
                </div>
                <div class="lumen-divider"></div>
                <h2 class="lumen-transcript-header">Archive</h2>
                <p class="lumen-empty">Nothing recorded yet.</p>
            </div>
            """

        entries = []
        for i in range(0, len(_history), 2):
            user_msg = _history[i]["content"] if i < len(_history) else ""
            ai_msg = _history[i+1]["content"] if i+1 < len(_history) else ""
            entries.append(f"""
            <div class="lumen-entry">
                <div class="lumen-entry-you">You</div>
                <div class="lumen-entry-text">{user_msg}</div>
                <div class="lumen-entry-ai">Lumen</div>
                <div class="lumen-entry-text">{ai_msg}</div>
            </div>
            """)

        return f"""
        <div class="lumen-app">
            <div class="lumen-brand">
                <h1 class="lumen-title">LUMEN</h1>
                <p class="lumen-subtitle">illuminate your story</p>
            </div>
            <div class="lumen-divider"></div>
            <h2 class="lumen-transcript-header">Archive</h2>
            {"".join(entries)}
        </div>
        """

    # BUILD THE OUTPUT - this variable will be displayed
    _output = (
        mo.vstack([
            mo.Html(_styles),
            mo.Html(_make_transcript_html()),
            mo.hstack([back_btn], justify="center"),
        ])
        if _view == "transcript"
        else mo.vstack([
            mo.Html(_styles),
            mo.Html(_make_chat_html()),
            mo.md("---"),
            user_input,
            mo.hstack([send_btn, reset_btn, transcript_btn], justify="center", gap=1),
        ])
    )

    # Display the output (last expression in cell)
    _output
    return


if __name__ == "__main__":
    app.run()
