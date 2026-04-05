# TRL & tooling cheat sheet

Minimal **copy-paste starters** for notebooks. **Not** runnable without `model`, `tok`, `ds`, `reward_funcs`, etc. **TRL APIs change**—verify against your installed `trl` version and [TRL docs](https://huggingface.co/docs/trl).

**Prerequisites (CUDA notebook base):**

```python
!pip install -q torch transformers datasets accelerate peft bitsandbytes trl wandb python-dotenv huggingface_hub
```

Template 10 (**DataDesigner**) needs NVIDIA’s optional stack and configured model aliases—not part of default `requirements-cuda.txt`.

---

## Template 1: SFT

```python
from trl import SFTTrainer, SFTConfig

trainer = SFTTrainer(
    model=model,
    tokenizer=tok,
    train_dataset=ds,
    peft_config=lora_cfg,
    args=SFTConfig(
        output_dir="./sft",
        learning_rate=2e-4,
        bf16=True,
        num_train_epochs=1,
    ),
)
trainer.train()
```

## Template 2: DPO

```python
from trl import DPOTrainer, DPOConfig

trainer = DPOTrainer(
    model="Qwen/Qwen2.5-7B-Instruct",
    train_dataset=pref_ds,
    args=DPOConfig(
        output_dir="./dpo",
        beta=0.1,
        learning_rate=5e-6,
        bf16=True,
    ),
)
trainer.train()
```

## Template 3: GRPO

```python
from trl import GRPOTrainer, GRPOConfig

trainer = GRPOTrainer(
    model="Qwen/Qwen2.5-7B-Instruct",
    reward_funcs=[accuracy_reward, format_reward],
    train_dataset=ds,
    args=GRPOConfig(
        output_dir="./grpo",
        num_generations=8,
        max_completion_length=512,
        bf16=True,
    ),
)
trainer.train()
```

## Template 4: PPO

```python
from trl import PPOConfig, PPOTrainer

trainer = PPOTrainer(
    config=PPOConfig(
        model_name=model_id,
        learning_rate=1.41e-5,
        kl_coef=0.05,
    ),
    model=policy,
    ref_model=ref,
    tokenizer=tok,
    dataset=ds,
)
for batch in trainer.dataloader:
    resps = trainer.generate(batch["input_ids"])
    rewards = rm(batch["input_ids"], resps)
    trainer.step(batch["input_ids"], resps, rewards)
```

## Template 5: Reward model

```python
from trl import RewardTrainer, RewardConfig
from transformers import AutoModelForSequenceClassification

model = AutoModelForSequenceClassification.from_pretrained(
    "Qwen/Qwen2.5-1.5B", num_labels=1
)
trainer = RewardTrainer(
    model=model,
    tokenizer=tok,
    train_dataset=pref_ds,
    args=RewardConfig(
        output_dir="./rm",
        learning_rate=1e-5,
        bf16=True,
    ),
)
trainer.train()
```

## Template 6: QLoRA config

```python
from transformers import AutoModelForCausalLM, BitsAndBytesConfig
import torch

bnb = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=torch.bfloat16,
    bnb_4bit_use_double_quant=True,
)
model = AutoModelForCausalLM.from_pretrained(
    model_id, quantization_config=bnb, device_map="auto"
)
```

## Template 7: DeepSpeed ZeRO-2 (JSON fragment)

```json
{
  "zero_optimization": {
    "stage": 2,
    "allgather_partitions": true,
    "allgather_bucket_size": 200000000,
    "overlap_comm": true,
    "reduce_scatter": true,
    "reduce_bucket_size": 200000000
  },
  "bf16": { "enabled": true }
}
```

## Template 8: OpenEnv-style FastAPI

```python
from fastapi import FastAPI

app = FastAPI()

@app.post("/reset")
async def reset():
    return {"text": "State", "step_count": 0}

@app.post("/step")
async def step(action: str):
    return {
        "observation": {"text": "New", "step_count": 1},
        "reward": compute_reward(action),
        "done": False,
    }
```

## Template 9: GRPO + vLLM

```python
from trl import GRPOTrainer, GRPOConfig

config = GRPOConfig(
    use_vllm=True,
    vllm_device="cuda:0",
    vllm_gpu_memory_utilization=0.7,
    num_generations=8,
    max_completion_length=512,
)
trainer = GRPOTrainer(
    model=model_id,
    reward_funcs=[reward_fn],
    args=config,
    train_dataset=ds,
)
trainer.train()
```

## Template 10: DataDesigner preference pairs

```python
import data_designer.config as dd
from data_designer.interface import DataDesigner

data_designer = DataDesigner()
config_builder = dd.DataDesignerConfigBuilder()

config_builder.add_column(
    dd.SamplerColumnConfig(
        name="task_domain",
        sampler_type=dd.SamplerType.CATEGORY,
        params=dd.CategorySamplerParams(
            values=[
                "Math Reasoning",
                "Code Generation",
                "Instruction Following",
                "Creative Writing",
            ],
        ),
    )
)

config_builder.add_column(
    dd.LLMTextColumnConfig(
        name="chosen_response",
        model_alias="nv-reasoning",
        prompt=(
            "Write a thorough, accurate response to this "
            "{{ task_domain }} task: {{ prompt }}"
        ),
    )
)

config_builder.add_column(
    dd.LLMTextColumnConfig(
        name="rejected_response",
        model_alias="nvidia-text",
        prompt="Write a brief, less detailed response to: {{ prompt }}",
    )
)

preview = data_designer.preview(config_builder=config_builder)
preview.display_sample_record()
```
