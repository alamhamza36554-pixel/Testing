import Preloader from "@/components/Preloader";
import TopBar from "@/components/TopBar";
import Navbar from "@/components/Navbar";
import Hero from "@/components/Hero";
import Intro from "@/components/Intro";
import StatsTruck from "@/components/StatsTruck";
import Services from "@/components/Services";
import Reliability from "@/components/Reliability";
import Ocean from "@/components/Ocean";
import WhyUs from "@/components/WhyUs";
import Testimonials from "@/components/Testimonials";
import Partners from "@/components/Partners";
import InsightsGrid from "@/components/InsightsGrid";
import FAQ from "@/components/FAQ";
import CTA from "@/components/CTA";
import Footer from "@/components/Footer";

export default function Home() {
  return (
    <>
      <Preloader />
      <TopBar />
      <Navbar />
      <main>
        <Hero />
        <Intro />
        <StatsTruck />
        <Services />
        <Reliability />
        <Ocean />
        <WhyUs />
        <Testimonials />
        <Partners />
        <InsightsGrid />
        <FAQ />
        <CTA />
      </main>
      <Footer />
    </>
  );
}
