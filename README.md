# Fisher Skewness – Assimetria de Fisher em Python

Este repositório apresenta uma implementação em **Python** para cálculo e visualização da **Assimetria de Fisher (Fisher Skewness)** utilizando dados sintéticos.

O projeto demonstra, de forma didática, como o coeficiente de assimetria mede a inclinação de uma distribuição estatística.

---

## 📌 O que é Assimetria de Fisher?

A **Assimetria de Fisher** (coeficiente de skewness) mede o grau de inclinação de uma distribuição em relação à sua média.

Matematicamente:

\[
\gamma_1 = \frac{\mu_3}{\sigma^3}
\]

Onde:

- \( \mu_3 \) = terceiro momento central  
- \( \sigma \) = desvio padrão  

### Interpretação

- γ₁ ≈ 0 → distribuição simétrica  
- γ₁ > 0 → assimetria positiva (cauda à direita)  
- γ₁ < 0 → assimetria negativa (cauda à esquerda)  

O conceito foi formalizado por **Ronald A. Fisher**, um dos principais nomes da estatística moderna.

---

## 🎯 Objetivo do Projeto

Demonstrar computacionalmente três situações clássicas:

1. Distribuição aproximadamente simétrica (Normal)
2. Distribuição com assimetria positiva (Exponencial)
3. Distribuição com assimetria negativa (Exponencial invertida)

Cada caso é:

- Gerado sinteticamente
- Avaliado numericamente
- Visualizado graficamente

---

## 📊 Exemplos Gerados

O script produz:

- Histogramas das distribuições
- Valor numérico da assimetria calculado manualmente
- Comparação visual entre os três cenários

---

## 🧮 Implementação

A assimetria é calculada manualmente utilizando a definição baseada no terceiro momento central:

```python
def fisher_skewness(data):
    mean = np.mean(data)
    std = np.std(data, ddof=0)
    third_moment = np.mean((data - mean)**3)
    return third_moment / (std**3)
````

---

## 🛠️ Requisitos

* Python 3.x
* NumPy
* Matplotlib

Instalação das dependências:

```bash
pip install numpy matplotlib
```

---

## ▶️ Como Executar

Clone o repositório:

```bash
git clone https://github.com/vitor-souza-ime/fisher.git
cd fisher
```

Execute o script:

```bash
python fisher.py
```

Os gráficos serão exibidos automaticamente.

---

## 📚 Aplicações

A assimetria é amplamente utilizada em:

* Estatística descritiva
* Análise exploratória de dados
* Finanças quantitativas
* Modelagem probabilística
* Econometria

---

## 👤 Autor

Vitor Souza

