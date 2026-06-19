import Link from "next/link";
import styles from "./auth-layout.module.css";

export default function AuthLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div className={styles.wrapper}>
      <header className={styles.header}>
        <Link href="/" className={styles.brand}>
          Video Max
        </Link>
      </header>
      <main className={styles.main}>{children}</main>
    </div>
  );
}
