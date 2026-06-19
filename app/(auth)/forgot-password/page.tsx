import type { Metadata } from "next";
import ForgotPasswordForm from "./ForgotPasswordForm";

export const metadata: Metadata = { title: "Reset password — Video Max" };

export default function ForgotPasswordPage() {
  return <ForgotPasswordForm />;
}
