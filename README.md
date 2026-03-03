# Deep_research

---

## 🚀 Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Hpro444/DeepResearch.git
```

---

### 2️⃣ Install Dependencies

Install all Python dependencies with:

```bash
pip install -r requirements.txt
```

### 3️⃣ Setup Ollama

If you don’t have **Ollama** installed, you can either install it directly or use Docker.

#### 💻 Local Installation

You can download Ollama from the official website:  
👉 [https://ollama.com/download](https://ollama.com/download)

#### 🐳 Using Docker

**For CPU:**

```bash
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

**For GPU:**

```bash
docker run -d --gpus=all -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

Then pull the desired model (for example, `qwen3:0.6b`):

```bash
docker exec -it ollama ollama pull qwen3:0.6b
```

For more details, visit the official Docker page:  
👉 [https://hub.docker.com/r/ollama/ollama](https://hub.docker.com/r/ollama/ollama)

---

### 4️⃣ Configure Ollama in `config.ini`

Depending on your setup, create a **`config.ini`** file in the project root and fill it as follows:

#### 🐳 If Using Docker

```ini
[Ollama]
ollama_url = http://host.docker.internal:11434
ollama_model = qwen3:0.6b
```

#### 💻 If Running Locally (No Docker)

```ini
[Ollama]
ollama_url = http://127.0.0.1:11434
ollama_model = qwen3:0.6b
```

#### 🌐 If Using a Remote Ollama Instance

```ini
[Ollama]
ollama_url = http://192.168.x.x:11434
ollama_model = qwen3:0.6b
```