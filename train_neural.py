from brain.neural_engine import train_model

if __name__ == "__main__":
    samples, vocabulary = train_model()
    print("ZX Neural Engine treinado com sucesso!")
    print(f"Exemplos de treino: {samples}")
    print(f"Características aprendidas: {vocabulary}")
    print("Modelo salvo em brain/zx_neural_model.json")
