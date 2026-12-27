import { rolagemMinima } from './rolarPara';
import { espaco } from './tokens';

const janela = { y: 100, altura: 500 };

test('o que já está inteiro na tela não move nada', () => {
  expect(rolagemMinima(janela, { y: 150, altura: 100 })).toBeNull();
});

test('o que nasce abaixo da dobra sobe só o necessário', () => {
  const destino = rolagemMinima(janela, { y: 650, altura: 120 });
  expect(destino).toBe(650 + 120 + espaco.l - 500);
});

test('o que não cabe na janela mostra o começo', () => {
  expect(rolagemMinima(janela, { y: 700, altura: 900 })).toBe(700 - espaco.m);
});

test('o que ficou acima volta a aparecer, sem posição negativa', () => {
  expect(rolagemMinima(janela, { y: 4, altura: 40 })).toBe(0);
});
