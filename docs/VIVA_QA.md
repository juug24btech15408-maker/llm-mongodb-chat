# Viva Questions and Answers

**What is an SLM?** A small language model that can run on normal computers while an LLM is usually larger and needs more resources.

**Did you train the model?** No. We used a pre-trained model through Ollama.

**Why MongoDB?** It stores flexible JSON-like documents, which are convenient for conversations and messages.

**How is chat memory implemented?** Recent messages are loaded from MongoDB and sent to the model as context.

**Why Docker?** It starts MongoDB and the application consistently with one command.

**What is streaming?** The backend sends reply pieces as they are generated instead of waiting for the whole response.
