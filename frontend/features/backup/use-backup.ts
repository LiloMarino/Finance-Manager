import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";

import { get, getApiErrorMessage, post } from "@/shared/lib/api";
import { invalidateKeys, queryKeys } from "@/shared/lib/query-keys";

export function useBackupStatus() {
  return useQuery({
    queryKey: queryKeys.backup,
    queryFn: () => get("/api/backup"),
  });
}

export function useBackupNow() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: () => post("/api/backup"),
    onSuccess: () => {
      toast.success("Backup feito.");
      return invalidateKeys(queryClient, [queryKeys.backup]);
    },
    onError: (error) => toast.error(getApiErrorMessage(error)),
  });
}
