// 1. Definição dos dados (O que sabemos)
const precoGasolina = 5.80; // Valor fixo
 let quantidadeLitrosDesejados = 18; // O cliente quer 18 litros

 // 2. A Lógica (O cálculo)
 let valorTotal = precoGasolina  *  quantidadeLitrosDesejados;

 // 3. A Saída (Mostrar o resultado)
 console.log("O valor total da  compra é: R$" + valorTotal.toFixed(2));