import { ToggleGroup, ToggleGroupItem } from "@/shared/components/ui/toggle-group";

/** Como o desconto à vista é informado: em % ou pelo preço à vista em R$. */
export type CashMode = "percent" | "price";

export function isCashMode(value: unknown): value is CashMode {
  return value === "percent" || value === "price";
}

export function cashModeLabel(mode: CashMode): string {
  return mode === "percent" ? "Desconto à vista" : "Preço à vista";
}

interface CashModeToggleProps {
  value: CashMode;
  onChange: (mode: CashMode) => void;
}

/** Fica ao lado do campo, na mesma linha, como o seletor do desconto do banco. */
export function CashModeToggle({ value, onChange }: CashModeToggleProps) {
  return (
    <ToggleGroup
      variant="segmented"
      size="sm"
      aria-label="Informar o desconto à vista em"
      value={[value]}
      onValueChange={([next]) => {
        if (isCashMode(next) && next !== value) onChange(next);
      }}
    >
      <ToggleGroupItem value="percent" aria-label="Desconto em %">
        %
      </ToggleGroupItem>
      <ToggleGroupItem value="price" aria-label="Preço à vista em R$">
        R$
      </ToggleGroupItem>
    </ToggleGroup>
  );
}
