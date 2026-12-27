import { useState } from 'react';
import { Modal, Pressable, ScrollView, Text, View, useWindowDimensions } from 'react-native';
import { Image } from 'expo-image';
import { X } from 'lucide-react-native';
import type { Bloco } from '../content/schema';
import { ILUSTRACOES } from '../content/ilustracoes';
import { useTema } from '../design/ThemeContext';
import { espaco, fonte, raio, tipo } from '../design/tokens';

type IlustracaoBloco = Pick<Extract<Bloco, { tipo: 'ilustracao' }>, 'imagem' | 'legenda'>;

// O papel das pranchas: a figura traz o próprio fundo claro, também no modo escuro.
const PAPEL = '#FFFBF7';
const AMPLIADA = 2.4;

// Tela cheia. No celular os nomes da prancha ficam pequenos: um toque
// amplia a figura, que passa a rolar nos dois sentidos, e outro reduz.
function FiguraAmpliada({ imagem, legenda, aoFechar }: IlustracaoBloco & { aoFechar: () => void }) {
  const { width, height } = useWindowDimensions();
  const { fonte: origem, razao } = ILUSTRACOES[imagem];
  const cabe = Math.min(width, (height - 120) * razao);
  const [ampliada, setAmpliada] = useState(false);
  const largura = ampliada ? cabe * AMPLIADA : cabe;
  const altura = largura / razao;
  return (
    <Modal visible transparent animationType="fade" onRequestClose={aoFechar}>
      <View style={{ flex: 1, backgroundColor: PAPEL }}>
        <ScrollView style={{ flex: 1 }} contentContainerStyle={{ flexGrow: 1, justifyContent: 'center' }}>
          <ScrollView horizontal style={{ flexGrow: 0 }} contentContainerStyle={{ flexGrow: 1, justifyContent: 'center' }}>
            <Pressable
              accessibilityRole="button"
              accessibilityLabel={ampliada ? 'Reduzir a figura' : 'Aumentar a figura'}
              onPress={() => setAmpliada((v) => !v)}
            >
              <Image
                source={origem}
                contentFit="contain"
                accessibilityLabel={legenda}
                style={{ width: largura, height: altura }}
              />
            </Pressable>
          </ScrollView>
        </ScrollView>
        <Pressable
          accessibilityRole="button"
          accessibilityLabel="Fechar a figura"
          onPress={aoFechar}
          style={{
            position: 'absolute',
            top: espaco.xxl,
            right: espaco.l,
            width: 44,
            height: 44,
            borderRadius: 22,
            alignItems: 'center',
            justifyContent: 'center',
            backgroundColor: '#141414',
          }}
        >
          <X size={22} color="#FFFFFF" />
        </Pressable>
      </View>
    </Modal>
  );
}

export function Ilustracao({ bloco }: { bloco: IlustracaoBloco }) {
  const { paleta, escala } = useTema();
  const [aberta, setAberta] = useState(false);
  const { fonte: origem, razao } = ILUSTRACOES[bloco.imagem];

  return (
    <View style={{ marginVertical: espaco.xl }}>
      <Pressable
        accessibilityRole="button"
        accessibilityLabel={`Ampliar a figura: ${bloco.legenda}`}
        onPress={() => setAberta(true)}
        style={{ backgroundColor: PAPEL, borderRadius: raio.m, overflow: 'hidden', padding: espaco.s }}
      >
        <Image source={origem} contentFit="contain" style={{ width: '100%', aspectRatio: razao }} />
      </Pressable>
      <Text
        android_hyphenationFrequency="full"
        style={{
          fontFamily: fonte.corpo,
          fontSize: Math.round(tipo.small * escala),
          lineHeight: Math.round(tipo.small * escala * 1.5),
          color: paleta.tinta2,
          textAlign: 'justify',
          marginTop: espaco.s,
        }}
      >
        {bloco.legenda}
      </Text>
      {aberta ? <FiguraAmpliada {...bloco} aoFechar={() => setAberta(false)} /> : null}
    </View>
  );
}
