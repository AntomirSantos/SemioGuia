import { useLocalSearchParams } from 'expo-router';
import { PortaoDeConteudo } from '../../anuncios/PortaoDeConteudo';
import { TelaAula } from '../../aulas/Aula';
import { sistemaDoTopicoId } from '../../entitlements/entitlements';

// Aula em passos de um tópico: /aula/<id do tópico>. Com ?rever=1, só o que travou.
export default function AulaRoute() {
  const { caminho, rever } = useLocalSearchParams<{ caminho: string | string[]; rever?: string }>();
  const topicoId = Array.isArray(caminho) ? caminho.join('/') : (caminho ?? '');
  return (
    <PortaoDeConteudo aba="guia" sistemaId={sistemaDoTopicoId(topicoId)} oQue="os tópicos, as manobras e as ilustrações">
      <TelaAula topicoId={topicoId} rever={rever === '1'} />
    </PortaoDeConteudo>
  );
}
