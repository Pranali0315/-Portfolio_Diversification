// frontend/my-app/src/pages/GoalForm.tsx
import { useForm } from "react-hook-form";
import { z } from "zod";
import { zodResolver } from "@hookform/resolvers/zod";
import api from "../api/client";

const schema = z.object({
  target_corpus: z.coerce.number().int().positive(),
  horizon: z.coerce.number().int().min(1).max(30),
  risk_profile: z.enum(["Conservative", "Moderate", "Aggressive"]),
});

type FormValues = z.infer<typeof schema>;

export default function GoalForm() {
  const { register, handleSubmit, formState: { errors, isSubmitting } } = useForm<FormValues>({
    resolver: zodResolver(schema),
    defaultValues: { target_corpus: 2500000, horizon: 10, risk_profile: "Aggressive" }
  });

  const onSubmit = async (data: FormValues) => {
    const res = await api.post("/inputs", data);
    const { user_input, allocation, sip } = res.data;
    alert(
      `Saved: ${user_input.id}\n` +
      `Alloc → Equity: ${(allocation.equity*100).toFixed(0)}%, Debt: ${(allocation.debt*100).toFixed(0)}%, Alts: ${(allocation.alts*100).toFixed(0)}%\n` +
      `Expected Return: ${(sip.expected_return_annual*100).toFixed(1)}%\n` +
      `Monthly SIP: ₹${sip.monthly_sip.toLocaleString("en-IN")}`
    );
  };

  return (
    <main style={{ maxWidth: 520, margin: "40px auto", fontFamily: "system-ui" }}>
      <h1>Goal-Based Portfolio Planner</h1>
      <form onSubmit={handleSubmit(onSubmit)} style={{ display: "grid", gap: 12 }}>
        <label>Target Corpus (₹)
          <input type="number" {...register("target_corpus")} />
          {errors.target_corpus && <small style={{ color: "crimson" }}>{errors.target_corpus.message}</small>}
        </label>
        <label>Horizon (years)
          <input type="number" {...register("horizon")} />
          {errors.horizon && <small style={{ color: "crimson" }}>{errors.horizon.message}</small>}
        </label>
        <label>Risk Profile
          <select {...register("risk_profile")}>
            <option>Conservative</option>
            <option>Moderate</option>
            <option>Aggressive</option>
          </select>
          {errors.risk_profile && <small style={{ color: "crimson" }}>{errors.risk_profile.message}</small>}
        </label>
        <button type="submit" disabled={isSubmitting}>{isSubmitting ? "Saving..." : "Save"}</button>
      </form>
    </main>
  );
}