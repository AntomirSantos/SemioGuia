import { render } from '@testing-library/react-native';
import { LeituraDeFicha, separarListas } from './leitura';
import { TextoRico } from './texto';

test('texto sem lista continua um trecho só', () => {
  expect(separarListas('Uma frase.\nOutra linha.')).toEqual([{ texto: 'Uma frase.\nOutra linha.' }]);
});

test('separa a frase de abertura da lista e troca o hífen por marcador', () => {
  expect(separarListas('Há três formas:\n- **Uma**: a.\n- Duas: b.')).toEqual([
    { texto: 'Há três formas:' },
    { itens: [{ marca: '•', texto: '**Uma**: a.' }, { marca: '•', texto: 'Duas: b.' }] },
  ]);
});

test('lista numerada guarda o número; linha recuada continua o item', () => {
  expect(separarListas('1. Primeiro\n   continua aqui\n2) Segundo')).toEqual([
    { itens: [{ marca: '1.', texto: 'Primeiro continua aqui' }, { marca: '2)', texto: 'Segundo' }] },
  ]);
});

test('hífen no meio da frase não vira lista', () => {
  expect(separarListas('O teste pré-sacral, na linha média.')).toHaveLength(1);
});

test('na ficha o texto alinha à esquerda; fora dela segue justificado', async () => {
  const dentro = await render(<LeituraDeFicha><TextoRico>Texto da ficha.</TextoRico></LeituraDeFicha>);
  const estilo = (no: { props: Record<string, any> }) => Object.assign({}, ...[no.props.style].flat(3));
  expect(estilo(dentro.getByText('Texto da ficha.')).textAlign).toBe('left');
  const fora = await render(<TextoRico>Texto do guia.</TextoRico>);
  expect(estilo(fora.getByText('Texto do guia.')).textAlign).toBe('justify');
});
