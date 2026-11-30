import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";
export const metadata:Metadata={title:"WorkbookPDF | Workspace",description:"A workbook workspace for subjects, grade levels, worksheet sections, question banks, answer keys, and printable learning packs."};
export default function RootLayout({children}:Readonly<{children:ReactNode}>){return <html lang="en"><body>{children}</body></html>}
