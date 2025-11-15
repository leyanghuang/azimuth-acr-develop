# Azimuth ACR  
Proprietary Audio Content Recognition (ACR) system for broadcast and live environments.  
Built under the Azimuth company — an NVIDIA Inception startup.

---

## Goal
Create an in-house ACR engine that:
- Identifies songs from radio and live recordings (even under crowd noise / echo)
- Operates locally on embedded hardware (CM4 monitors) to reduce cloud costs
- Integrates with Azimuth’s airplay and charting pipelines

---

## Current Phase
**Phase 0 – Foundation**
- Repository setup  
- Supabase data connection (`radio_snippets` bucket)  
- Initial feature exploration notebooks (spectrograms, noise analysis)  

**Next Phase – Feature Engineering + Baseline Model**
- Build noise-robust audio embeddings (YAMNet / PaSST)
- Benchmark retrieval accuracy with FAISS index
- Plan GPU usage through NVIDIA Inception credits

---

## Tech Stack
Python • PyTorch • Librosa • Torchaudio • FAISS • Supabase • AWS for large storage / scaling • NVIDIA GPU Infra

---

## Repo Structure
notebooks/
src/
├─ data/
├─ models/
└─ utils/
requirements.txt
README.md
