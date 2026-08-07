import type { Metadata } from "next";
import Navbar from "@/components/Navbar";
import TopBar from "@/components/TopBar";
import Footer from "@/components/Footer";
import InsightsIndex from "@/components/InsightsIndex";

export const metadata: Metadata = {
  title: "Insights — Oneleg Logistics",
  description:
    "Freight market updates, company news and case studies from the Oneleg Logistics team.",
};

export default function InsightsPage() {
  return (
    <>
      <TopBar />
      <Navbar />
      <main className="mx-auto min-h-screen max-w-[1440px] px-5 pb-24 pt-40 md:px-10 md:pt-48">
        <p className="eyebrow mb-4">Insights</p>
        <h1 className="display mb-14 max-w-3xl text-4xl uppercase md:mb-20 md:text-7xl">
          What&apos;s moving in your industry
        </h1>
        <InsightsIndex />
      </main>
      <Footer />
    </>
  );
}
