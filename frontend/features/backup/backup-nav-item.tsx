import { DatabaseBackup } from "lucide-react";

import { useBackupNow, useBackupStatus } from "@/features/backup/use-backup";
import { SidebarMenuButton, SidebarMenuItem } from "@/shared/components/ui/sidebar";

function isToday(date: Date): boolean {
  return date.toDateString() === new Date().toDateString();
}

// Ao lado do botão, só a hora quando o backup é de hoje, e só o dia quando é de antes
function shortStamp(date: Date): string {
  return isToday(date)
    ? date.toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" })
    : date.toLocaleDateString("pt-BR", { day: "2-digit", month: "2-digit" });
}

export function BackupNavItem() {
  const { data } = useBackupStatus();
  const backupNow = useBackupNow();
  const lastAt = data?.last_at ? new Date(data.last_at) : null;
  const hint = lastAt
    ? `Último backup: ${lastAt.toLocaleString("pt-BR", { dateStyle: "short", timeStyle: "short" })}`
    : "Nenhum backup ainda";

  return (
    <SidebarMenuItem>
      <SidebarMenuButton
        tooltip={{ children: hint, hidden: false }}
        disabled={backupNow.isPending}
        onClick={() => backupNow.mutate()}
      >
        <DatabaseBackup />
        <span>Fazer backup</span>
        {lastAt && (
          <span className="text-caption text-muted-foreground ml-auto group-data-[collapsible=icon]:hidden">
            {shortStamp(lastAt)}
          </span>
        )}
      </SidebarMenuButton>
    </SidebarMenuItem>
  );
}
