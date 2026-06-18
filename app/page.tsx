import HeroSection from "@/components/landing/HeroSection";
import FeatureHighlights from "@/components/landing/FeatureHighlights";
import styles from "./page.module.css";

export default function LandingPage() {
  return (
    <main className={styles.page}>
      <HeroSection />
      <FeatureHighlights />
    </main>
  );
}
