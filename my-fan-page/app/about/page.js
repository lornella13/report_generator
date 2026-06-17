import Link from "next/link";
import styles from "./about.module.css";

export default function About() {
  return (
    <main className={styles.container}>
      {/* Soft, clean navigation bar */}
      <nav className={styles.nav}>
        <Link href="/" className={styles.navLink}>🏠 Home</Link>
        <Link href="/about" className={styles.navLinkActive}>ℹ️ About</Link>
      </nav>

      {/* Main Beautiful Card Layout */}
      <section className={styles.profileCard}>
        <div className={styles.avatarGlow}>🌸</div>
        <h1 className={styles.title}>About this page</h1>
        <p className={styles.bio}>
          Hi! I'm <span className={styles.highlight}>Keza</span>, and this is my collection of my favourites video games.
        </p>
      </section>

      {/* Elegant, centered footer */}
      <footer className={styles.footer}>
        Built with ✨ by <span className={styles.heartName}>Keza Leilla Ornella</span> with Next.js 🩵
      </footer>
    </main>
  );
}
