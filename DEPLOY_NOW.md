# Deploy VidGenius AI Staging - Step by Step

## 🚀 Ready to Deploy!

Everything is configured and ready. Follow these exact steps:

### Step 1: Get DigitalOcean API Token
1. Go to: https://cloud.digitalocean.com/account/api/tokens
2. Click "Generate New Token"
3. Name: `VidGenius Deploy`
4. Scope: `Full Access`
5. Copy the generated token

### Step 2: Authenticate doctl
```bash
doctl auth init
# Paste your token when prompted
```

### Step 3: Deploy to Staging
```bash
cd "/Users/gauravtrehan/Catrack Dropbox/Gaurav Trehan/Mac (2)/Desktop/vidgenius-ai"
./deploy-staging.sh
```

## ✅ What's Already Configured

### OAuth Setup (COMPLETE)
- **Google Cloud Project**: VidGenius AI
- **Client ID**: `YOUR_GOOGLE_CLIENT_ID`
- **Client Secret**: `YOUR_GOOGLE_CLIENT_SECRET`
- **Redirect URI**: `https://staging.vidgenius.ai/auth/google/callback`

### Environment Variables (READY)
- All staging environment variables configured
- OAuth credentials updated
- API URLs pointing to staging.vidgenius.ai
- CORS configured for staging domain

### Docker Configuration (READY)
- Backend and frontend Docker configurations
- Database connections configured
- Redis setup included

## 📱 After Deployment

1. **Access your app**: https://staging.vidgenius.ai
2. **Test OAuth**: Click "Connect YouTube Channel"
3. **Monitor logs**: Check DigitalOcean App Platform dashboard

## 🛠 Troubleshooting

If deployment fails:
1. Check doctl authentication: `doctl account get`
2. Verify token has full access permissions
3. Check DigitalOcean dashboard for error logs

## 📞 Next Steps After Deployment

1. ✅ Test the staging application
2. ✅ Verify YouTube OAuth flow
3. ✅ Check all features work on staging domain
4. 🔄 Make any necessary adjustments
5. 🚀 Ready for production deployment

---

**Current Status**: Ready to deploy! Run the commands above to launch your staging environment.