# Its just a poc, nothing to see here.

## Uma simples POC na utilização de mediapipe e opencv (contrib).

O presente script se originou de uma aula da Asimov Academy, no entanto, me deparei com o fatídico problema de versões diferentes do python e, por conseguinte, das bibliotecas.

## Por que isso é um problema?
A versão utilizada nas aulas, utilizava uma versão bem diferenciada da lib mediapipe, tanto nas aulas quanto em tutoriais no youtube:
- mp.solutions.hands -> Esse amigo não existe nas versões mais recentes, inclusive na documentação sugere utilizar [tasks](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker/python#live-): 

Versão do python utilizada aqui: 3.13.5

## Como utilizar?

Recomendo rodar isso dentro de um venv, feito o aviso:
Instale as bibliotecas

``` pip install -r requirements ```

E então, rode o arquivo principal

```python main.py```

~ That's all folks!