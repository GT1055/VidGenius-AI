'use client';

import { useState } from 'react';
import Link from 'next/link';
import { Check, Star, Zap, TrendingUp, Users, Shield } from 'lucide-react';

export default function PricingPage() {
  const [isYearly, setIsYearly] = useState(true);

  const plans = [
    {
      name: 'Starter',
      description: 'Perfect for individual creators getting started',
      monthlyPrice: 9,
      yearlyPrice: 7,
      color: 'from-blue-500 to-cyan-500',
      features: [
        'Up to 3 YouTube channels',
        'Basic AI title & description optimization',
        'Keyword research tools',
        'Performance analytics',
        '50 AI-generated titles/month',
        'Email support',
        'Mobile app access'
      ],
      limitations: [
        'Limited to English language',
        'Basic templates only'
      ]
    },
    {
      name: 'Professional',
      description: 'Best for growing creators and small teams',
      monthlyPrice: 29,
      yearlyPrice: 24,
      color: 'from-purple-500 to-pink-500',
      popular: true,
      features: [
        'Up to 10 YouTube channels',
        'Advanced AI content generation',
        'A/B testing for titles & thumbnails',
        'Competitor analysis',
        'Unlimited AI generations',
        'Multi-language support (8 languages)',
        'Cross-platform optimization',
        'Priority support',
        'Bulk operations',
        'Custom templates',
        'Team collaboration (3 members)'
      ],
      limitations: []
    },
    {
      name: 'Enterprise',
      description: 'For agencies and large content teams',
      monthlyPrice: 99,
      yearlyPrice: 79,
      color: 'from-emerald-500 to-teal-500',
      features: [
        'Unlimited YouTube channels',
        'White-label solution',
        'Custom AI model training',
        'Advanced analytics & reporting',
        'API access',
        'All languages supported',
        'Dedicated account manager',
        '24/7 phone support',
        'Custom integrations',
        'Team collaboration (unlimited)',
        'Advanced security features',
        'SLA guarantee'
      ],
      limitations: []
    }
  ];

  const faqs = [
    {
      q: "Can I switch plans anytime?",
      a: "Yes! You can upgrade or downgrade your plan at any time. Changes take effect immediately and we'll pro-rate any differences."
    },
    {
      q: "Do you offer refunds?",
      a: "We offer a 30-day money-back guarantee for all paid plans. If you're not satisfied, we'll refund your payment in full."
    },
    {
      q: "How does AI content generation work?",
      a: "Our AI analyzes your channel, trending topics, and successful content patterns to generate optimized titles, descriptions, and tags that drive more views and engagement."
    },
    {
      q: "Is there a free trial?",
      a: "Yes! All plans come with a 14-day free trial. No credit card required to start."
    },
    {
      q: "What languages do you support?",
      a: "We support 8+ languages including English, Hindi, Punjabi, Tamil, Telugu, Bengali, Marathi, and Gujarati, with more being added regularly."
    }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-white to-slate-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <Link href="/" className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center text-white font-bold">V</div>
              <div className="text-xl font-bold text-gray-900">VidGenius AI</div>
            </Link>

            <nav className="hidden md:flex space-x-8">
              <Link href="/" className="text-gray-700 hover:text-blue-600 font-medium">Home</Link>
              <Link href="/landing" className="text-gray-700 hover:text-blue-600 font-medium">Features</Link>
              <Link href="/pricing" className="text-blue-600 font-medium">Pricing</Link>
            </nav>

            <div className="flex items-center space-x-4">
              <Link href="/dashboard" className="text-gray-700 hover:text-blue-600 font-medium">Dashboard</Link>
              <Link href="/dashboard" className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg font-medium">
                Start Free Trial
              </Link>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="pt-20 pb-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <div className="mb-8">
            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
              Simple, Transparent
              <span className="bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent"> Pricing</span>
            </h1>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Choose the perfect plan for your YouTube growth journey. All plans include our core AI optimization features.
            </p>
          </div>

          {/* Billing Toggle */}
          <div className="flex items-center justify-center mb-12">
            <div className="bg-gray-100 p-1 rounded-xl">
              <button
                onClick={() => setIsYearly(false)}
                className={`px-6 py-2 rounded-lg text-sm font-medium transition-all ${
                  !isYearly ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-600'
                }`}
              >
                Monthly
              </button>
              <button
                onClick={() => setIsYearly(true)}
                className={`px-6 py-2 rounded-lg text-sm font-medium transition-all ${
                  isYearly ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-600'
                }`}
              >
                Yearly
                <span className="ml-2 bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">Save 30%</span>
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Pricing Cards */}
      <section className="pb-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid md:grid-cols-3 gap-8">
            {plans.map((plan, index) => (
              <div
                key={plan.name}
                className={`relative bg-white rounded-2xl shadow-xl border ${
                  plan.popular ? 'border-purple-200 shadow-purple-100' : 'border-gray-200'
                } overflow-hidden transform hover:scale-105 transition-all duration-300`}
              >
                {plan.popular && (
                  <div className="absolute top-0 left-0 right-0 bg-gradient-to-r from-purple-500 to-pink-500 text-white text-center py-2 text-sm font-semibold">
                    <Star className="inline w-4 h-4 mr-1" />
                    Most Popular
                  </div>
                )}

                <div className={`p-8 ${plan.popular ? 'pt-16' : ''}`}>
                  <div className="text-center mb-8">
                    <div className={`w-16 h-16 mx-auto mb-4 rounded-2xl bg-gradient-to-br ${plan.color} flex items-center justify-center`}>
                      <span className="text-2xl text-white font-bold">{plan.name[0]}</span>
                    </div>

                    <h3 className="text-2xl font-bold text-gray-900 mb-2">{plan.name}</h3>
                    <p className="text-gray-600 mb-6">{plan.description}</p>

                    <div className="mb-6">
                      <span className="text-4xl font-bold text-gray-900">
                        ${isYearly ? plan.yearlyPrice : plan.monthlyPrice}
                      </span>
                      <span className="text-gray-600 ml-2">/month</span>
                      {isYearly && (
                        <div className="text-sm text-green-600 font-medium">
                          Billed yearly (${plan.yearlyPrice * 12})
                        </div>
                      )}
                    </div>

                    <button className={`w-full bg-gradient-to-r ${plan.color} text-white font-semibold py-3 px-6 rounded-xl hover:shadow-lg transform hover:scale-105 transition-all duration-200`}>
                      Start Free Trial
                    </button>
                  </div>

                  <div className="space-y-4">
                    <div className="text-sm font-semibold text-gray-900 mb-3">Everything included:</div>
                    {plan.features.map((feature, idx) => (
                      <div key={idx} className="flex items-start space-x-3">
                        <Check className="w-5 h-5 text-green-500 flex-shrink-0 mt-0.5" />
                        <span className="text-gray-700 text-sm">{feature}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Features Comparison */}
      <section className="py-20 bg-slate-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">Why Choose VidGenius AI?</h2>
            <p className="text-xl text-gray-600">Powerful features that drive real results for YouTube creators</p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            <div className="bg-white p-8 rounded-2xl shadow-lg text-center">
              <div className="w-16 h-16 mx-auto mb-6 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-2xl flex items-center justify-center">
                <Zap className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-4">AI-Powered Optimization</h3>
              <p className="text-gray-600">Generate high-converting titles, descriptions, and tags using advanced AI trained on millions of successful YouTube videos.</p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-lg text-center">
              <div className="w-16 h-16 mx-auto mb-6 bg-gradient-to-br from-purple-500 to-pink-500 rounded-2xl flex items-center justify-center">
                <TrendingUp className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-4">Proven Results</h3>
              <p className="text-gray-600">Our users see an average 3.2x increase in engagement and 85% improvement in search visibility within 30 days.</p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-lg text-center">
              <div className="w-16 h-16 mx-auto mb-6 bg-gradient-to-br from-emerald-500 to-teal-500 rounded-2xl flex items-center justify-center">
                <Users className="w-8 h-8 text-white" />
              </div>
              <h3 className="text-xl font-bold text-gray-900 mb-4">Multi-Language Support</h3>
              <p className="text-gray-600">Optimize content in 8+ languages including Hindi, Punjabi, Tamil, and more to reach global audiences.</p>
            </div>
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section className="py-20">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">Frequently Asked Questions</h2>
            <p className="text-xl text-gray-600">Everything you need to know about VidGenius AI</p>
          </div>

          <div className="space-y-6">
            {faqs.map((faq, index) => (
              <div key={index} className="bg-white p-6 rounded-2xl shadow-lg">
                <h3 className="text-lg font-semibold text-gray-900 mb-3">{faq.q}</h3>
                <p className="text-gray-600">{faq.a}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-gradient-to-r from-blue-600 to-purple-600">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl md:text-4xl font-bold text-white mb-6">
            Ready to Transform Your YouTube Performance?
          </h2>
          <p className="text-xl text-blue-100 mb-8">
            Join thousands of creators who've boosted their performance with VidGenius AI
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/dashboard" className="bg-white text-blue-600 font-semibold py-4 px-8 rounded-xl hover:bg-gray-50 transform hover:scale-105 transition-all duration-200">
              Start Free Trial - No Credit Card Required
            </Link>
            <button className="border-2 border-white text-white font-semibold py-4 px-8 rounded-xl hover:bg-white hover:text-blue-600 transition-all duration-200">
              Schedule Demo
            </button>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-slate-900 text-white py-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid md:grid-cols-4 gap-8">
            <div>
              <div className="flex items-center space-x-3 mb-4">
                <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center text-white font-bold">V</div>
                <div className="text-xl font-bold">VidGenius AI</div>
              </div>
              <p className="text-slate-400">AI-Powered YouTube SEO Optimization for creators worldwide.</p>
            </div>

            <div>
              <h3 className="font-semibold mb-4">Product</h3>
              <div className="space-y-2 text-slate-400">
                <div>Features</div>
                <div>Pricing</div>
                <div>API</div>
                <div>Integrations</div>
              </div>
            </div>

            <div>
              <h3 className="font-semibold mb-4">Company</h3>
              <div className="space-y-2 text-slate-400">
                <div>About</div>
                <div>Blog</div>
                <div>Careers</div>
                <div>Contact</div>
              </div>
            </div>

            <div>
              <h3 className="font-semibold mb-4">Support</h3>
              <div className="space-y-2 text-slate-400">
                <div>Help Center</div>
                <div>Community</div>
                <div>Status</div>
                <div>Security</div>
              </div>
            </div>
          </div>

          <div className="border-t border-slate-800 mt-12 pt-8 text-center text-slate-400">
            <p>&copy; 2025 VidGenius AI. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </div>
  );
}