import Link from "next/link";
import styles from "./HeroSection.module.css";

export default function HeroSection() {
  return (
    <section className={styles.section}>
      <div className={styles.content}>
        <h1 className={styles.title}>Video Max</h1>
        <p className={styles.tagline}>
          Your private video library with automatic AI transcription. Upload
          any video and navigate its content through interactive, synchronized
          transcripts.
        </p>
      </div>
      <div className={styles.cta}>
        <Link href="/register" className={styles.ctaPrimary}>
          Sign Up
        </Link>
        <Link href="/login" className={styles.ctaSecondary}>
          Log In
        </Link>
      </div>
    </section>
  );
}
