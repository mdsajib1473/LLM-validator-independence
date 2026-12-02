BLOBS = r"C:\Users\ADMIN\.ollama\models\blobs"

MODELS = {
    "qwen2.5-7b-q4": {
        "family": "qwen2.5", "size": "7B", "quant": "Q4_K_M",
        "ollama_tag": "qwen2.5:7b",
        "digest": "2bada8a7450677000f678be90653b85d364de7db25eb5ea54136ada5f3933730",
    },
    "qwen2.5-7b-q8": {
        "family": "qwen2.5", "size": "7B", "quant": "Q8_0",
        "ollama_tag": "qwen2.5:7b-instruct-q8_0",
        "digest": "3603045b543e1c0dfb27f126a3642e7f805e480b84c4781e3d848ace971cba7a",
    },
    "qwen2.5-14b-q4": {
        "family": "qwen2.5", "size": "14B", "quant": "Q4_K_M",
        "ollama_tag": "qwen2.5:14b",
        "digest": "2049f5674b1e92b4464e5729975c9689fcfbf0b0e4443ccf10b5339f370f9a54",
    },
    "llama3.1-8b-q4": {
        "family": "llama3.1", "size": "8B", "quant": "Q4_K_M",
        "ollama_tag": "llama3.1:8b-instruct-q4_K_M",
        "digest": "667b0c1932bc6ffc593ed1d03f895bf2dc8dc6df21db3042284a6f4416b06a29",
    },
    "llama3.1-8b-q8": {
        "family": "llama3.1", "size": "8B", "quant": "Q8_0",
        "ollama_tag": "llama3.1:8b-instruct-q8_0",
        "digest": "cc04e85e1f866a5ba87dd66b5260f0cb32354e2c66505e86a7ac3c0092272b7d",
    },
    "gemma4-e4b-q4": {
        "family": "gemma4", "size": "E4B", "quant": "Q4_K_M",
        "ollama_tag": "gemma4-e4b-q4-text:test",
        "digest": "370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c",
    },
    "gemma4-e4b-q8": {
        "family": "gemma4", "size": "E4B", "quant": "Q8_0",
        "ollama_tag": "gemma4-e4b-q8-text:test",
        "digest": "38e6c022cc27cf948a903d228c4485bb221f004e7b9a34e6c076f7e7aee22592",
    },
    "mistral-7b-q4": {
        "family": "mistral", "size": "7B", "quant": "Q4_K_M",
        "ollama_tag": "mistral:7b-instruct-v0.3-q4_K_M",
        "digest": "f5074b1221da0f5a2910d33b642efa5b9eb58cfdddca1c79e16d7ad28aa2b31f",
    },
    "mistral-7b-q8": {
        "family": "mistral", "size": "7B", "quant": "Q8_0",
        "ollama_tag": "mistral:7b-instruct-v0.3-q8_0",
        "digest": "6e3f7757a149db5a1acc9d1e8efa55ca5ccb6e0bf402f312369a4eca0ad390a0",
    },
    "phi4-14b-q4": {
        "family": "phi4", "size": "14B", "quant": "Q4_K_M",
        "ollama_tag": "phi4:14b",
        "digest": "fd7b6731c33c57f61767612f56517460ec2d1e2e5a3f0163e0eb3d8d8cb5df20",
        "roster": "block_i_candidate",
    },
    "gemma3-12b-q4": {
        "family": "gemma3", "size": "12B", "quant": "Q4_K_M",
        "ollama_tag": "gemma3-12b-q4-text:test",
        "digest": "13576eb6dd8d9d04b4da04d015ff343968628d3c2984195569d9d3585651d4f1",
        "roster": "block_i_candidate",
    },
}

Q4_SMOKE = ["qwen2.5-7b-q4", "qwen2.5-14b-q4", "llama3.1-8b-q4", "gemma4-e4b-q4", "mistral-7b-q4"]


def blob_path(key):
    return BLOBS + "\\sha256-" + MODELS[key]["digest"]
