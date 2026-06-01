from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Conversation, Message
from .forms import MessageForm
from items.models import Item

@login_required
def start_conversation(request, item_pk):
    item = get_object_or_404(Item, pk=item_pk)
    if item.reported_by == request.user:
        return redirect('item_detail', pk=item_pk)
    conv, created = Conversation.objects.get_or_create(
        item=item,
        starter=request.user,
        receiver=item.reported_by
    )
    return redirect('conversation_detail', pk=conv.pk)

@login_required
def conversation_detail(request, pk):
    conv = get_object_or_404(Conversation, pk=pk)
    if request.user not in [conv.starter, conv.receiver]:
        return redirect('home')

    conv.messages.filter(is_read=False).exclude(sender=request.user).update(is_read=True)

    # All conversations for left panel
    conversations = Conversation.objects.filter(
        starter=request.user
    ) | Conversation.objects.filter(
        receiver=request.user
    )
    conversations = conversations.order_by('-created_at')

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.conversation = conv
            msg.sender = request.user
            msg.save()
            return redirect('conversation_detail', pk=conv.pk)
    else:
        form = MessageForm()

    return render(request, 'messaging/conversation.html', {
        'conv': conv,
        'messages': conv.messages.order_by('timestamp'),
        'conversations': conversations,
        'form': form,
    })

@login_required
def inbox(request):
    conversations = Conversation.objects.filter(
        starter=request.user
    ) | Conversation.objects.filter(
        receiver=request.user
    )
    conversations = conversations.order_by('-created_at')
    return render(request, 'messaging/inbox.html', {'conversations': conversations})