# Selected paper implementations

| Paper | Level | Project | Reuse | Data | Hardware | Compare with paper |
|---|---|---|---|---|---|---|
| P07 U-Net | Re-implement from the paper | CV-009 | Your own PyTorch code | Oxford-IIIT Pet masks | Free GPU (Colab/Kaggle) | Qualitative (different dataset) + IoU |
| P03 Grad-CAM | Re-implement | CV-006, CV-014 | Your code; check against the official repo | Your trained models | CPU is fine | Heatmaps on the same image classes |
| P01 ResNet | Re-implement a small ResNet | CV-005 extension | torchvision for reference | CIFAR-10 | Free GPU | The paper reports CIFAR-10 results for small ResNets: compare trend, not exact numbers |
| P11 RAG | Re-build the idea, not the exact model | LLM-006, LLM-007 | Your RAG code | Your papers | Local | Retrieval metrics on your eval set |
| P19 LoRA | Use the method via PEFT | LLM-014 | PEFT library | Your instruction set | Free GPU | Trainable-parameter count and quality vs full fine-tuning (small model) |

Milestones for each: (1) list the exact settings from the paper, (2) run the baseline, (3) run your implementation, (4) write a results table with *honest* differences and possible reasons.
Use [templates/research-implementation.md](../../templates/research-implementation.md).
