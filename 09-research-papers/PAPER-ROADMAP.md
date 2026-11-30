# Paper Reading Roadmap

24 papers, foundational → advanced. **All verified** against the arXiv API (title, authors, year) on 2026-11-30; code links are the authors' official repositories where they exist.

Each paper gets two sessions: **Pass 1** (abstract, introduction, figures, conclusion: what and why) and **Pass 2** (method and experiments: how; then fill the notes).

| # | Paper | Year · Venue | Topic | Level | Why read it | Used in |
|---|---|---|---|---|---|---|
| P01 | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | 2016 · CVPR 2016 | Computer Vision / Deep Learning | Medium | Residual connections are used in almost every modern network. | CV-005, CV-006 |
| P02 | ["Why Should I Trust You?": Explaining the Predictions of Any Classifier](https://arxiv.org/abs/1602.04938) | 2016 · KDD 2016 | Explainable AI | Easy | A readable first research paper and the basis of model explanations. | NLP-002, CV-014 |
| P03 | [Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization](https://arxiv.org/abs/1610.02391) | 2017 · ICCV 2017 | Explainable AI / Computer Vision | Medium | You implement it in CV-006 and CV-014. | CV-006, CV-014 |
| P04 | [You Only Look Once: Unified, Real-Time Object Detection](https://arxiv.org/abs/1506.02640) | 2016 · CVPR 2016 | Object Detection | Medium | The origin of the YOLO family you already use. | CV-008, CV-012 |
| P05 | [Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks](https://arxiv.org/abs/1506.01497) | 2015 · NeurIPS 2015 | Object Detection | Hard | The classic two-stage detector to compare with YOLO. | CV-008 |
| P06 | [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781) | 2013 · ICLR 2013 Workshop | NLP / Embeddings | Easy | The start of word embeddings, which lead to everything in NLP and LLMs. | NLP-004 |
| P07 | [U-Net: Convolutional Networks for Biomedical Image Segmentation](https://arxiv.org/abs/1505.04597) | 2015 · MICCAI 2015 | Image Segmentation | Medium | You implement it from the paper in CV-009. | CV-009 |
| P08 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | 2017 · NeurIPS 2017 | NLP / Transformers | Hard | The Transformer is the foundation of BERT, GPT and every modern LLM. | NLP-006, all LLM projects |
| P09 | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805) | 2019 · NAACL 2019 | NLP / Pretraining | Medium | The model behind NLP-006 and NLP-009 fine-tuning. | NLP-006, NLP-009 |
| P10 | [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084) | 2019 · EMNLP 2019 | NLP / Semantic Search | Medium | The basis of the sentence-transformers library used in your search and RAG projects. | NLP-007, LLM-005 |
| P11 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) | 2020 · NeurIPS 2020 | LLMs / RAG | Medium | The paper that named RAG, which you build in LLM-006. | LLM-006, LLM-007 |
| P12 | [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](https://arxiv.org/abs/2010.11929) | 2021 · ICLR 2021 | Computer Vision / Transformers | Medium | Transformers replaced CNNs in many vision tasks. | CV-006 extension |
| P13 | [Mask R-CNN](https://arxiv.org/abs/1703.06870) | 2017 · ICCV 2017 | Instance Segmentation | Hard | Extends detection to pixel-level masks. | CV-009 extension |
| P14 | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) | 2022 · NeurIPS 2022 | LLMs / Prompting | Easy | Explains why 'think step by step' style prompts work. | LLM-002 |
| P15 | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | 2020 · NeurIPS 2020 | LLMs | Medium | Introduced in-context learning at scale (GPT-3). | LLM-001, LLM-002 |
| P16 | [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020) | 2021 · ICML 2021 | Multimodal AI | Medium | CLIP links images and text, which is the base of multimodal AI. | CV-015 |
| P17 | [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) | 2023 · ICLR 2023 | AI Agents | Medium | The core pattern behind tool-using AI agents. | LLM-011, LLM-013 |
| P18 | [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) | 2023 · NeurIPS 2023 | AI Agents / Tool Use | Medium | Shows how models learn when to call tools. | LLM-008 |
| P19 | [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) | 2022 · ICLR 2022 | LLMs / Fine-tuning | Medium | The standard cheap way to fine-tune large models. | LLM-014 |
| P20 | [FaceForensics++: Learning to Detect Manipulated Facial Images](https://arxiv.org/abs/1901.08971) | 2019 · ICCV 2019 | Deepfake Detection | Medium | A key benchmark paper for deepfake detection research. | CV-014 |
| P21 | [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) | 2022 · NeurIPS 2022 | LLMs / Alignment | Hard | Explains how chat models are trained (InstructGPT, RLHF). | LLM-014 |
| P22 | [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) | 2020 · NeurIPS 2020 | Generative AI | Hard | The foundation of modern image generation. | Future generative project |
| P23 | [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752) | 2022 · CVPR 2022 | Generative AI | Hard | The paper behind Stable Diffusion. | Future generative project |
| P24 | [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485) | 2023 · NeurIPS 2023 | Multimodal LLMs | Hard | The LLaVA model you use in CV-016. | CV-016 |
