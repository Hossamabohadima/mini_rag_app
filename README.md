# mini_rag_app
this is RAG model for question answering.
## Requirements

- Python 3.14.4 or later

#### Install python using miniconda 

1) Download and install miniConda form [here](https://www.anaconda.com/docs/getting-started/miniconda/system-requirements)

2) create new enviroment using following command:
```bash 
$ conda create -n mini_rag_app Python=3.14
```
3) activate enviroment using following command:
```bash 
$ conda activate mini_rag_app  
```


###(Optional) Setup you command line interface for better readability
```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

###(Optional) install pip if not avilable
```bash
conda install -n mini_rag_app python pip -y
```
## Installation

### install required packedge 
```bash 
$ pip install -r requirements.txt 
```

### setup enviroment variables

```bash 
$ cp ,env.example .env 
```
set your enviroment variables  in `.env` files. like `OPENAI_API_KEY` value.
## Run the FastAPI server (Development Mode)
```bash 
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
```