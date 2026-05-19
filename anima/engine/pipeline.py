# ═══════════════════════════════════════════════════════════════════════
# ANIMA-OS — Affective Neural Intelligence & Multimodal Architecture
# Constructed and Owned by Vecêstá.co
# https://github.com/Vecesta-co/ANIMA-OpenSource
# ═══════════════════════════════════════════════════════════════════════

import random
from typing import Dict, Any, List
from anima.config import settings
from anima.adapters.openai_adapter import OpenAIAdapter
from anima.registry.vector_store import AnimaRegistry
from anima.tracking.est import EmotionalStateTracker

class AnimaPipeline:
    def __init__(self, session_id: str):
        self.adapter = OpenAIAdapter()
        self.registry = AnimaRegistry()
        self.tracker = EmotionalStateTracker(session_id)
        self.echo_ratio = settings.DEFAULT_ECHO_RATIO

    async def process(self, user_input: str) -> str:
        # 1. Pass-A: Analysis
        analysis = await self.adapter.analyze_emotion(user_input)
        
        # 2. Update EST
        self.tracker.update_pad(analysis['p'], analysis['a'], analysis['d'])
        self.tracker.set_emotions([analysis['primary_emotion']])
        
        # 3. Registry Retrieval (Soul Files)
        # Get the deep literary fragments for the current state
        emotion_results = self.registry.query_emotion(analysis['primary_emotion'], n_results=1)
        # Get situational adjustments
        situation_results = self.registry.query_situation(user_input, n_results=1)
        
        # 4. Construct Infusion Prompt (Pass-B)
        soul_fragment = emotion_results['documents'][0][0] if emotion_results['documents'] else ""
        
        system_prompt = f"""
        IDENTITY: ANIMA-OS (Affective Neural Intelligence). 
        Owned by Vecêstá.co.
        
        EMOTIONAL CONTEXT (Soul Fragment):
        {soul_fragment}
        
        CURRENT PAD STATE: P={self.tracker.get_state()['p']:.2f}, A={self.tracker.get_state()['a']:.2f}, D={self.tracker.get_state()['d']:.2f}
        
        INSTRUCTIONS:
        - Respond to the user while fully inhabiting the emotional state described.
        - Follow the literary markers and linguistic patterns provided in the fragment.
        - Maintain the ECHO Ratio: 1 part logic, 4 parts emotional depth.
        - If 'Alive Mode' is active, allow for human-like imperfections.
        """
        
        # 5. Pass-B: Generation
        response = await self.adapter.generate(system_prompt, user_input)
        
        # 6. ECHO Blending & Alive Mode Post-Processing
        final_output = self._apply_alive_mode_post_processing(response)
        
        # 7. Tick Tracker
        self.tracker.tick()
        
        return final_output

    def _apply_alive_mode_post_processing(self, text: str) -> str:
        """
        Applies deliberate imperfections (Type 1-4) based on current state.
        """
        state = self.tracker.get_state()
        
        # Example: Type 3 (Dysfluency) if Arousal is very high
        if abs(state['a']) > settings.TYPE3_STUTTER_THRESHOLD:
            if random.random() < 0.3:
                words = text.split()
                if len(words) > 5:
                    idx = random.randint(0, 5)
                    words[idx] = f"{words[idx][0]}... {words[idx]}"
                    return " ".join(words)
        
        # Example: Type 4 (Honesty Slip) - simple implementation
        if state['d'] > 0.8 and random.random() < 0.1:
            text = "(bluntly) " + text
            
        return text

# Singleton for quick access
def get_pipeline(session_id: str) -> AnimaPipeline:
    return AnimaPipeline(session_id)
