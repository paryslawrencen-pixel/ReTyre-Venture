# ReTyre Website Deployment Guide

Since ReTyre is a static website (HTML/CSS/JS), it is very easy and cheap (often free) to host. You do not need expensive "web hosting" like GoDaddy or Bluehost unless you really want it.

## Step 1: Buy a Domain Name
You need a URL (e.g., `retyre-insulation.co.uk`).

1. **Choose a Registrar**:
   - **Namecheap** (Recommended for ease of use)
   - **Cloudflare** (Best for price/security)
   - **Google Domains** (Squarespace now)
   - **123 Reg** (Common in UK, but watch for upsells)

2. **Search & Buy**:
   - Go to the registrar site.
   - Search for `retyre-insulation.co.uk` (or `.com`).
   - Purchase it (approx £10-15/year).
   - **Important**: You *only* need the domain. **Do not** buy "Hosting", "Website Builder", or "Email" yet if they try to upsell you.

## Step 2: Host the Website (Free Options)
Because your site is just files, you can use high-performance 'static hosting'.

### Option A: Netlify (Easiest)
1. Go to [netlify.com](https://www.netlify.com/) and sign up.
2. Drag and drop the `ReTyre` folder (the one containing `index.html`) directly onto their dashboard.
3. Your site will be online instantly with a random name (e.g., `retyre-1234.netlify.app`).

### Option B: Vercel
1. Go to [vercel.com](https://vercel.com).
2. Install Vercel CLI or upload via their dashboard.
3. Similar to Netlify, it's free and fast.

## Step 3: Connect Domain to Hosting
Once your site is on Netlify/Vercel:
1. Go to "Site Settings" > "Domain Management".
2. Click "Add Custom Domain".
3. Enter `retyre-insulation.co.uk`.
4. Follow the instructions to update your **DNS Records** at your registrar (where you bought the domain).
   - Usually, this means adding an **A Record** or **CNAME** pointing to Netlify/Vercel.

## Summary
- **Cost**: ~£10/year for domain. £0 for hosting.
- **Maintenance**: None. The site won't "crash" because it's just static files.
